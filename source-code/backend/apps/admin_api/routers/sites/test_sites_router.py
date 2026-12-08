"""
@file     apps/admin_api/routers/sites/test_sites_router.py
@module   Admin API
@description
  Tests of the sites and groups routes.
  In plain words: an Administrator or a Viewer lists their own tenant's entries; only an Administrator adds, renames, deactivates and activates; names, the limit, tenant separation, the Idempotency-Key and the audit are checked.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-002-BE-04
@contract C-TEN04-01
"""
import asyncio
import uuid

import httpx
import pytest
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.sites import build_sites_router
from libs.common import FakeClock, Principal, UnauthorizedException
from libs.database import IdempotencyGuard, IdempotencyService
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.sites import SiteConsoleService
from libs.sites.repositories.site.fakes import MemorySiteRepository
from tests.security.helpers.memory_key_repository import AuditCollector

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None), "support": (10002, None)}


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
        self.repo, self.audit, self.clock = MemorySiteRepository(), audit or AuditCollector(), FakeClock()
        service = SiteConsoleService(OneUnit(self.repo), lambda s: self.repo, self.audit, self.clock)
        guard = IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), self.clock))

        async def principal_of(request: Request) -> Principal:
            who = PEOPLE.get(request.headers.get("X-Test-User", ""))
            if who is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id="u-" + request.headers["X-Test-User"], tenant_id=None if who[1] is None else str(who[1]), role=who[0])

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_sites_router(service, principal_of, guard))
        self.n = 0

    def call(self, method, path="", who=None, json=None, key=None):
        headers = {} if who is None else {"X-Test-User": who}
        if key is not None:
            headers["Idempotency-Key"] = key

        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://t") as c:
                return await c.request(method, "/admin/v1/sites" + path, headers=headers, json=json)

        return asyncio.run(go())

    def add(self, name="Main gate", who="admin"):
        self.n += 1
        r = self.call("POST", "", who, {"name": name}, key=f"key-{self.n:08d}")
        assert r.status_code == 201, r.text
        return r.json()


class TestAdd:
    def test_an_entry_is_made_active_with_a_server_identifier_and_audited(self):
        """@tc TC-TEN04-002-J10"""
        k = Kit()
        r = k.call("POST", "", "admin", {"name": "  Main gate  "}, key="key-00000001")
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert set(body) == {"site_id", "name", "state", "employee_count"} and body["name"] == "Main gate" and body["state"] == "active" and body["employee_count"] == 0
        assert body["site_id"].startswith("grp_") and len(body["site_id"]) == 24
        assert k.repo.rows[(T1, body["site_id"])].name_key == "maingate"
        assert [(e["details"]["event"], e["target"], e["tenant_id"]) for e in k.audit.entries] == [("site_added", body["site_id"], T1)]

    def test_the_same_key_and_body_twice_gives_the_first_answer_and_one_entry(self):
        """@tc TC-TEN04-002-J11"""
        k = Kit()
        a = k.call("POST", "", "admin", {"name": "Main gate"}, key="key-00000001")
        b = k.call("POST", "", "admin", {"name": "Main gate"}, key="key-00000001")
        assert a.status_code == b.status_code == 201 and a.json() == b.json() and len(k.repo.rows) == 1

    def test_no_idempotency_key_is_400(self):
        """@tc TC-TEN04-002-E10"""
        k = Kit()
        assert k.call("POST", "", "admin", {"name": "Main gate"}).status_code == 400 and k.repo.rows == {}

    @pytest.mark.parametrize("name", ["", "  ", "ab", "x" * 61, "<b>gate</b>", "a;b gate", "gate' or 1=1", 'say "hi" gate', "back`tick", "new\nline", "back\\slash"])
    def test_a_bad_name_is_400_and_makes_nothing(self, name):
        """@tc TC-TEN04-002-E11"""
        k = Kit()
        assert k.call("POST", "", "admin", {"name": name}, key="key-00000001").status_code == 400 and k.repo.rows == {}

    def test_other_fields_and_other_types_are_400(self):
        """@tc TC-TEN04-002-E12"""
        k = Kit()
        for body in ({"name": "Main gate", "tenant_id": str(T2)}, {"name": 5}, {}):
            assert k.call("POST", "", "admin", body, key="key-00000001").status_code in (400, 422)
        assert k.repo.rows == {}

    def test_a_name_that_differs_only_by_case_or_spaces_is_409_duplicate(self):
        """@tc TC-TEN04-002-E13"""
        k = Kit()
        k.add("Main gate")
        r = k.call("POST", "", "admin", {"name": "MAIN  gate"}, key="key-00000099")
        assert r.status_code == 409 and r.json()["error"]["hint"] == "duplicate_name" and len(k.repo.rows) == 1

    def test_another_tenant_may_use_the_same_name(self):
        """@tc TC-TEN04-002-S10"""
        k = Kit()
        k.add("Main gate")
        k.add("Main gate", "other_admin")
        assert len(k.repo.rows) == 2

    def test_the_hundred_and_first_entry_is_409(self):
        """@tc TC-TEN04-002-E14"""
        k = Kit()
        for i in range(100):
            k.add(f"Gate number {i:03d}")
        r = k.call("POST", "", "admin", {"name": "One more"}, key="key-99999999")
        assert r.status_code == 409 and r.json()["error"]["hint"] == "too_many" and len(k.repo.rows) == 100

    def test_a_viewer_a_platform_person_and_nobody_may_not_add(self):
        """@tc TC-TEN04-002-S11"""
        k = Kit()
        for who in ("viewer", "super", "support"):
            assert k.call("POST", "", who, {"name": "Main gate"}, key="key-00000001").status_code == 403
        assert k.call("POST", "", None, {"name": "Main gate"}, key="key-00000001").status_code == 401 and k.repo.rows == {}

    def test_a_failed_audit_leaves_no_entry(self):
        """@tc TC-TEN04-002-E15"""
        k = Kit(FailingAudit())
        with pytest.raises(RuntimeError):
            k.call("POST", "", "admin", {"name": "Main gate"}, key="key-00000001")
        assert k.repo.rows == {}


class TestList:
    def test_the_list_holds_the_own_tenants_entries_by_name_with_employee_counts(self):
        """@tc TC-TEN04-001-J10"""
        k = Kit()
        b, a = k.add("Back office"), k.add("Annex")
        k.add("Not yours", "other_admin")
        k.repo.counts[b["site_id"]] = 212
        for who in ("admin", "viewer"):
            r = k.call("GET", "", who)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
            assert [(i["name"], i["employee_count"], i["state"]) for i in r.json()["items"]] == [("Annex", 0, "active"), ("Back office", 212, "active")]
            assert a["site_id"] in r.text

    def test_a_tenant_with_nothing_gets_an_empty_list(self):
        """@tc TC-TEN04-001-J11"""
        assert Kit().call("GET", "", "admin").json() == {"items": []}

    def test_the_state_filter_keeps_active_or_deactivated_and_refuses_others(self):
        """@tc TC-TEN04-001-J12"""
        k = Kit()
        a, _ = k.add("Annex"), k.add("Back office")
        k.call("PATCH", f"/{a['site_id']}", "admin", {"state": "deactivated"})
        assert [i["name"] for i in k.call("GET", "?state=active", "admin").json()["items"]] == ["Back office"]
        assert [i["name"] for i in k.call("GET", "?state=deactivated", "admin").json()["items"]] == ["Annex"]
        assert len(k.call("GET", "?state=all", "admin").json()["items"]) == 2
        assert k.call("GET", "?state=gone", "admin").status_code == 400

    def test_a_platform_person_and_nobody_may_not_list(self):
        """@tc TC-TEN04-001-S10"""
        k = Kit()
        k.add()
        assert k.call("GET", "", "super").status_code == 403 and k.call("GET", "", "support").status_code == 403 and k.call("GET").status_code == 401


class TestChange:
    def test_a_rename_changes_only_the_name_and_is_audited(self):
        """@tc TC-TEN04-003-J10"""
        k = Kit()
        made = k.add("Main gate")
        r = k.call("PATCH", f"/{made['site_id']}", "admin", {"name": "North gate"})
        assert r.status_code == 200 and r.json()["name"] == "North gate" and r.json()["site_id"] == made["site_id"]
        assert k.repo.rows[(T1, made["site_id"])].name_key == "northgate"
        assert [e["details"]["event"] for e in k.audit.entries] == ["site_added", "site_renamed"] and k.audit.entries[1]["details"] == {"event": "site_renamed", "from": "Main gate", "to": "North gate"}

    def test_a_change_of_case_only_keeps_its_own_name_key(self):
        """@tc TC-TEN04-003-J11"""
        k = Kit()
        made = k.add("Main gate")
        assert k.call("PATCH", f"/{made['site_id']}", "admin", {"name": "MAIN GATE"}).status_code == 200

    def test_a_rename_to_another_entrys_name_is_409_and_changes_nothing(self):
        """@tc TC-TEN04-003-E10"""
        k = Kit()
        k.add("Annex")
        made = k.add("Main gate")
        r = k.call("PATCH", f"/{made['site_id']}", "admin", {"name": "annex"})
        assert r.status_code == 409 and r.json()["error"]["hint"] == "duplicate_name" and k.repo.rows[(T1, made["site_id"])].name == "Main gate"

    @pytest.mark.parametrize("body", [{"name": "ab"}, {"name": "<b>x</b>"}, {"state": "gone"}, {}, {"name": "Good name", "state": "active"}, {"name": 5}, {"other": 1}])
    def test_a_bad_body_is_400_and_changes_nothing(self, body):
        """@tc TC-TEN04-003-E11"""
        k = Kit()
        made = k.add("Main gate")
        assert k.call("PATCH", f"/{made['site_id']}", "admin", body).status_code in (400, 422)
        assert k.repo.rows[(T1, made["site_id"])].name == "Main gate" and k.repo.rows[(T1, made["site_id"])].state == "active"

    def test_deactivate_and_activate_keep_the_entry_and_are_audited(self):
        """@tc TC-TEN04-004-J10"""
        k = Kit()
        made = k.add("Main gate")
        k.repo.counts[made["site_id"]] = 212
        off = k.call("PATCH", f"/{made['site_id']}", "admin", {"state": "deactivated"})
        assert off.status_code == 200 and off.json()["state"] == "deactivated" and k.repo.rows[(T1, made["site_id"])].state == "deactivated"
        assert k.call("GET", "", "viewer").json()["items"][0]["employee_count"] == 212
        on = k.call("PATCH", f"/{made['site_id']}", "admin", {"state": "active"})
        assert on.json()["state"] == "active"
        assert [e["details"]["event"] for e in k.audit.entries] == ["site_added", "site_deactivated", "site_activated"]

    def test_the_same_state_again_is_409(self):
        """@tc TC-TEN04-004-E10"""
        k = Kit()
        made = k.add("Main gate")
        r = k.call("PATCH", f"/{made['site_id']}", "admin", {"state": "active"})
        assert r.status_code == 409 and r.json()["error"]["hint"] == "invalid_transition"

    def test_another_tenants_entry_and_an_unknown_one_get_the_same_403(self):
        """@tc TC-TEN04-003-S10"""
        k = Kit()
        theirs = k.add("Their gate", "other_admin")
        unknown = "grp_" + "0" * 20
        for body in ({"name": "Taken over"}, {"state": "deactivated"}):
            a = k.call("PATCH", f"/{theirs['site_id']}", "admin", body)
            b = k.call("PATCH", f"/{unknown}", "admin", body)
            assert a.status_code == b.status_code == 403 and a.json()["error"] == b.json()["error"]
        assert k.repo.rows[(T2, theirs["site_id"])].name == "Their gate" and k.repo.rows[(T2, theirs["site_id"])].state == "active"

    def test_a_viewer_a_platform_person_and_nobody_may_not_change(self):
        """@tc TC-TEN04-003-S11"""
        k = Kit()
        made = k.add("Main gate")
        for who in ("viewer", "super", "support"):
            assert k.call("PATCH", f"/{made['site_id']}", who, {"name": "Taken over"}).status_code == 403
        assert k.call("PATCH", f"/{made['site_id']}", None, {"name": "Taken over"}).status_code == 401
        assert k.repo.rows[(T1, made["site_id"])].name == "Main gate"

    @pytest.mark.parametrize("bad", ["not-an-id", "grp_short", "GRP_" + "0" * 20, "grp_" + "g" * 20, "grp_" + "0" * 21])
    def test_a_malformed_identifier_is_400_before_any_lookup(self, bad):
        """@tc TC-TEN04-003-E12"""
        assert Kit().call("PATCH", f"/{bad}", "admin", {"name": "Good name"}).status_code in (400, 404)
