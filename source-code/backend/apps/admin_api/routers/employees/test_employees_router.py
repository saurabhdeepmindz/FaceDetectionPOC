"""
@file     apps/admin_api/routers/employees/test_employees_router.py
@module   Admin API
@description
  Tests of the employee routes.
  In plain words: an Administrator or a Viewer lists their own tenant's employees with search, filters, sort and paging; only an Administrator edits, deactivates and reactivates; tenant separation, validation, conflicts and the audit are checked; no face data is ever in a reply.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001, US-TEN02-002, US-TEN02-003
@subtask  ST-TEN02-002-BE-04
@contract C-TEN02-01
"""
import asyncio
import uuid

import httpx
import pytest
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.employees import build_employees_router
from libs.common import Principal, UnauthorizedException
from libs.employees import EmployeeConsoleService
from libs.employees.repositories.employee_console.fakes import MemoryEmployeeConsoleRepository
from tests.security.helpers.memory_key_repository import AuditCollector

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None), "support": (10002, None)}
G_MAIN, G_OFF, G_NONE = "grp_main", "grp_off", "grp_legacy"


class OneUnit:
    def __init__(self, repo):
        self._repo = repo

    async def run(self, scope, steps):
        back = dict(self._repo.rows)
        try:
            return [await step(None) for step in steps]
        except BaseException:
            self._repo.rows.clear()
            self._repo.rows.update(back)
            raise


class FailingAudit(AuditCollector):
    async def record(self, **entry):
        raise RuntimeError("audit down")


class Kit:
    def __init__(self, audit=None):
        self.repo, self.audit = MemoryEmployeeConsoleRepository(), audit or AuditCollector()
        self.repo.groups[(T1, G_MAIN)] = ("Main gate", "active")
        self.repo.groups[(T1, "grp_two")] = ("Back office", "active")
        self.repo.groups[(T1, G_OFF)] = ("Annex", "deactivated")
        self.repo.groups[(T2, G_MAIN)] = ("Their gate", "active")
        service = EmployeeConsoleService(OneUnit(self.repo), lambda s: self.repo, self.audit)

        async def principal_of(request: Request) -> Principal:
            who = PEOPLE.get(request.headers.get("X-Test-User", ""))
            if who is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id="u-" + request.headers["X-Test-User"], tenant_id=None if who[1] is None else str(who[1]), role=who[0])

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_employees_router(service, principal_of))

    def call(self, method, path="", who=None, json=None):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://t") as c:
                return await c.request(method, "/admin/v1/employees" + path, headers={} if who is None else {"X-Test-User": who}, json=json)

        return asyncio.run(go())

    def edit(self, row, who="admin", **over):
        body = {"name": row.name, "group_id": row.group_id, "custom_details": row.custom_details, "version": row.version, **over}
        return self.call("PUT", f"/{row.id}", who, body)


def seeded():
    k = Kit()
    a = k.repo.put(T1, "E-1001", "Asha Rao", G_MAIN, details="Night shift")
    b = k.repo.put(T1, "E-1002", "Bilal Khan", "grp_two", face=False)
    c = k.repo.put(T1, "E-1003", "Chitra Menon", G_MAIN, active=False)
    k.repo.put(T2, "E-9001", "Not Yours", G_MAIN)
    return k, a, b, c


class TestList:
    def test_the_list_holds_the_own_tenants_employees_with_no_face_data(self):
        """@tc TC-TEN02-001-J10"""
        k, a, _, _ = seeded()
        for who in ("admin", "viewer"):
            r = k.call("GET", "", who)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
            body = r.json()
            assert body["next_cursor"] is None and [i["employee_id"] for i in body["items"]] == ["E-1001", "E-1002", "E-1003"]
            assert set(body["items"][0]) == {"id", "employee_id", "name", "group_id", "group_name", "active", "has_face_data", "custom_details", "version"}
            assert body["items"][0]["group_name"] == "Main gate" and body["items"][1]["has_face_data"] is False
        assert "Not Yours" not in r.text and "template" not in r.text and "embedding" not in r.text and a.id in r.text

    def test_search_matches_id_name_and_group_name_ignoring_case(self):
        """@tc TC-TEN02-001-J11"""
        k, *_ = seeded()
        names = lambda q: [i["name"] for i in k.call("GET", f"?q={q}", "admin").json()["items"]]  # noqa: E731
        assert names("e-1002") == ["Bilal Khan"] and names("CHITRA") == ["Chitra Menon"] and names("main") == ["Asha Rao", "Chitra Menon"] and names("nobody") == []

    def test_typed_wildcards_are_plain_characters_in_the_real_store_form(self):
        """@tc TC-TEN02-001-S10"""
        from libs.employees.repositories.employee_console.database import _like
        assert _like("50%_off\\") == "%50\\%\\_off\\\\%"

    def test_state_group_and_sort_and_order(self):
        """@tc TC-TEN02-001-J12"""
        k, *_ = seeded()
        ids = lambda qs: [i["employee_id"] for i in k.call("GET", "?" + qs, "admin").json()["items"]]  # noqa: E731
        assert ids("state=active") == ["E-1001", "E-1002"] and ids("state=deactivated") == ["E-1003"]
        assert ids(f"group_id={G_MAIN}") == ["E-1001", "E-1003"]
        assert ids("sort=name&order=desc") == ["E-1003", "E-1002", "E-1001"] and ids("sort=employee_id&order=desc") == ["E-1003", "E-1002", "E-1001"]

    def test_paging_gives_an_opaque_cursor_and_a_last_page_with_none(self):
        """@tc TC-TEN02-001-J13"""
        k = Kit()
        for i in range(5):
            k.repo.put(T1, f"E-{i:04d}", f"Person {i}", G_MAIN)
        first = k.call("GET", "?limit=2", "admin").json()
        second = k.call("GET", f"?limit=2&cursor={first['next_cursor']}", "admin").json()
        third = k.call("GET", f"?limit=2&cursor={second['next_cursor']}", "admin").json()
        assert [i["employee_id"] for i in first["items"] + second["items"] + third["items"]] == [f"E-{i:04d}" for i in range(5)] and third["next_cursor"] is None
        assert "o:" not in first["next_cursor"]

    @pytest.mark.parametrize("qs", ["state=gone", "sort=salary", "order=sideways", "limit=0", "limit=201", "limit=abc", "cursor=garbage!", "cursor=eDox", "group_id=a%20b", "q=" + "x" * 101])
    def test_a_bad_parameter_is_400_and_returns_nothing(self, qs):
        """@tc TC-TEN02-001-E10"""
        k, *_ = seeded()
        r = k.call("GET", "?" + qs, "admin")
        assert r.status_code == 400 and "E-1001" not in r.text

    def test_the_largest_page_is_200_and_the_default_is_50(self):
        """@tc TC-TEN02-001-E11"""
        k = Kit()
        for i in range(60):
            k.repo.put(T1, f"E-{i:04d}", f"Person {i}", G_MAIN)
        assert len(k.call("GET", "", "admin").json()["items"]) == 50 and len(k.call("GET", "?limit=200", "admin").json()["items"]) == 60

    def test_a_platform_person_and_nobody_may_not_list(self):
        """@tc TC-TEN02-001-S11"""
        k, *_ = seeded()
        assert k.call("GET", "", "super").status_code == 403 and k.call("GET", "", "support").status_code == 403 and k.call("GET").status_code == 401

    def test_a_group_of_another_tenant_finds_nothing(self):
        """@tc TC-TEN02-001-S12"""
        k, *_ = seeded()
        k.repo.put(T2, "E-9002", "Theirs Too", "grp_theirs")
        assert k.call("GET", "?group_id=grp_theirs", "admin").json()["items"] == []


class TestEdit:
    def test_an_edit_changes_name_group_and_details_not_the_id_and_audits_the_field_names_only(self):
        """@tc TC-TEN02-002-J10"""
        k, a, *_ = seeded()
        r = k.edit(a, name="Asha R. Rao", group_id="grp_two", custom_details="Day shift")
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert (body["employee_id"], body["name"], body["group_id"], body["group_name"], body["custom_details"], body["has_face_data"]) == ("E-1001", "Asha R. Rao", "grp_two", "Back office", "Day shift", True)
        assert body["version"] != a.version
        assert k.audit.entries[0]["details"] == {"event": "employee_edited", "fields": ["name", "group_id", "custom_details"]} and k.audit.entries[0]["target"] == a.id
        assert "Asha" not in str(k.audit.entries)

    def test_a_save_with_an_old_version_is_409_changed_and_nothing_is_saved(self):
        """@tc TC-TEN02-002-E10"""
        k, a, *_ = seeded()
        assert k.edit(a, name="First").status_code == 200
        r = k.edit(a, name="Second")
        assert r.status_code == 409 and r.json()["error"]["hint"] == "changed" and k.repo.rows[(T1, a.id)].name == "First"

    @pytest.mark.parametrize("over", [{"name": ""}, {"name": "   "}, {"name": "x" * 101}, {"name": "<b>x</b>"}, {"name": "a\nb"}, {"custom_details": "x" * 501}, {"custom_details": "<i>"}, {"group_id": "a b"}, {"group_id": ""}, {"version": ""}])
    def test_a_bad_value_is_400_and_changes_nothing(self, over):
        """@tc TC-TEN02-002-E11"""
        k, a, *_ = seeded()
        assert k.edit(a, **over).status_code in (400, 422) and k.repo.rows[(T1, a.id)] == a

    def test_other_fields_such_as_a_new_employee_id_or_face_data_are_refused(self):
        """@tc TC-TEN02-002-E12"""
        k, a, *_ = seeded()
        for extra in ({"employee_id": "E-7777"}, {"is_active": False}, {"embedding": [1, 2]}, {"tenant_id": str(T2)}):
            body = {"name": a.name, "group_id": a.group_id, "custom_details": "", "version": a.version, **extra}
            assert k.call("PUT", f"/{a.id}", "admin", body).status_code in (400, 422)
        assert k.repo.rows[(T1, a.id)] == a

    def test_a_group_must_be_an_active_group_of_the_tenant_unless_the_employee_is_already_in_it(self):
        """@tc TC-TEN02-002-E13"""
        k, a, *_ = seeded()
        for group in ("grp_unknown", G_OFF):
            assert k.edit(a, group_id=group).status_code == 400
        inside = k.repo.put(T1, "E-2000", "In Annex", G_OFF)
        assert k.edit(inside, name="Still in Annex").status_code == 200
        legacy = k.repo.put(T1, "E-2001", "Legacy Group", G_NONE)
        assert k.edit(legacy, name="Legacy kept").status_code == 200 and k.edit(legacy, group_id="grp_two", version=k.repo.rows[(T1, legacy.id)].version).status_code == 200

    def test_the_same_employee_id_in_the_new_group_is_409_id_in_group(self):
        """@tc TC-TEN02-002-E14"""
        k, a, *_ = seeded()
        k.repo.put(T1, "E-1001", "Same ID elsewhere", "grp_two")
        r = k.edit(a, group_id="grp_two")
        assert r.status_code == 409 and r.json()["error"]["hint"] == "id_in_group" and k.repo.rows[(T1, a.id)].group_id == G_MAIN

    def test_a_failed_audit_leaves_the_old_values(self):
        """@tc TC-TEN02-002-E15"""
        k = Kit(FailingAudit())
        a = k.repo.put(T1, "E-1001", "Asha Rao", G_MAIN)
        with pytest.raises(RuntimeError):
            k.edit(a, name="Changed")
        assert k.repo.rows[(T1, a.id)] == a

    def test_another_tenants_employee_and_an_unknown_one_get_the_same_404(self):
        """@tc TC-TEN02-002-S10"""
        k, *_ = seeded()
        theirs = next(r for (t, _), r in k.repo.rows.items() if t == T2)
        a = k.edit(theirs)
        b = k.call("PUT", f"/{uuid.uuid4()}", "admin", {"name": "X", "group_id": G_MAIN, "custom_details": "", "version": "v1"})
        s1 = k.call("PATCH", f"/{theirs.id}", "admin", {"state": "deactivated"})
        assert a.status_code == b.status_code == s1.status_code == 404 and a.json()["error"] == b.json()["error"] and k.repo.rows[(T2, theirs.id)].active is True

    def test_a_viewer_a_platform_person_and_nobody_may_not_edit(self):
        """@tc TC-TEN02-002-S11"""
        k, a, *_ = seeded()
        for who in ("viewer", "super", "support"):
            assert k.edit(a, who=who, name="Taken over").status_code == 403
        assert k.call("PUT", f"/{a.id}", None, {"name": "X", "group_id": G_MAIN, "custom_details": "", "version": a.version}).status_code == 401
        assert k.repo.rows[(T1, a.id)] == a

    def test_a_path_that_is_not_an_employee_id_is_400_or_422_before_any_lookup(self):
        """@tc TC-TEN02-002-E16"""
        k = Kit()
        assert k.call("PUT", "/E-1001", "admin", {"name": "X", "group_id": G_MAIN, "custom_details": "", "version": "v1"}).status_code in (400, 422)
        assert k.call("PATCH", "/not-a-uuid", "admin", {"state": "active"}).status_code in (400, 422)


class TestState:
    def test_deactivate_and_reactivate_keep_the_employee_and_its_face_data_and_are_audited(self):
        """@tc TC-TEN02-003-J10"""
        k, a, *_ = seeded()
        off = k.call("PATCH", f"/{a.id}", "admin", {"state": "deactivated"})
        assert off.status_code == 200 and off.json()["active"] is False and off.json()["has_face_data"] is True and off.json()["name"] == "Asha Rao"
        assert [i["active"] for i in k.call("GET", "?q=E-1001", "viewer").json()["items"]] == [False]
        on = k.call("PATCH", f"/{a.id}", "admin", {"state": "active"})
        assert on.json()["active"] is True
        assert [e["details"]["event"] for e in k.audit.entries] == ["employee_deactivated", "employee_reactivated"]

    def test_the_same_state_again_is_409_and_a_bad_state_is_400(self):
        """@tc TC-TEN02-003-E10"""
        k, a, _, c = seeded()
        r = k.call("PATCH", f"/{a.id}", "admin", {"state": "active"})
        assert r.status_code == 409 and r.json()["error"]["hint"] == "invalid_transition"
        assert k.call("PATCH", f"/{c.id}", "admin", {"state": "deactivated"}).status_code == 409
        for body in ({"state": "gone"}, {}, {"state": "active", "name": "X"}):
            assert k.call("PATCH", f"/{a.id}", "admin", body).status_code in (400, 422)

    def test_a_viewer_a_platform_person_and_nobody_may_not_change_the_state(self):
        """@tc TC-TEN02-003-S10"""
        k, a, *_ = seeded()
        for who in ("viewer", "super", "support"):
            assert k.call("PATCH", f"/{a.id}", who, {"state": "deactivated"}).status_code == 403
        assert k.call("PATCH", f"/{a.id}", None, {"state": "deactivated"}).status_code == 401 and k.repo.rows[(T1, a.id)].active is True
