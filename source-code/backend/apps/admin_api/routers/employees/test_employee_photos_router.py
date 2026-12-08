"""
@file     apps/admin_api/routers/employees/test_employee_photos_router.py
@module   Admin API
@description
  Tests of the two photo routes: enrol one employee with a photo, and replace a photo.
  In plain words: only an Administrator; a group must be an active group; the same ID in the group is 409; a refused photo stores nothing and the old face stays; no pipeline is 503; the photo is never in an answer, the audit or a log.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-001, US-TEN03-002, US-TEN03-005
@subtask  ST-TEN03-001-BE-04
@contract C-TEN03-01
@owasp   A01 A03 A04 AC-SEC-TEN-10-01
"""
import asyncio
import base64
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.employees import build_employees_router
from libs.common import FakeClock, Principal, UnauthorizedException
from libs.database import IdempotencyGuard, IdempotencyService
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.employees import EmployeeConsoleService, EmployeePhotoService
from libs.employees.repositories.employee_console.fakes import MemoryEmployeeConsoleRepository
from libs.pipeline import PhotoRejectedException
from tests.security.helpers.memory_key_repository import AuditCollector

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None)}
PHOTO = base64.b64encode(b"not-a-real-photo-just-test-bytes").decode()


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


class StandInPipeline:
    """Stores like the real pipeline would (employee and face together) or refuses the photo; keeps what it was given."""

    def __init__(self, repo, refuse=None):
        self.repo, self.refuse, self.commands = repo, refuse, []

    async def enroll(self, command):
        self.commands.append(command)
        if self.refuse is not None:
            raise PhotoRejectedException(self.refuse, "Photo refused", "Take a new photo facing the camera.")
        tenant = uuid.UUID(command.tenant_id)
        old = await self.repo.find(tenant, command.group_id, command.external_user_id)
        if old is None:
            self.repo.put(tenant, command.external_user_id, command.full_name, command.group_id, details=command.metadata.get("custom_details", ""))
        else:
            self.repo._swap(tenant, old, has_face_data=True)
        return {"enrolled": True}


class Kit:
    def __init__(self, audit=None, pipeline=True):
        self.repo, self.audit, self.clock = MemoryEmployeeConsoleRepository(), audit or AuditCollector(), FakeClock()
        self.repo.groups[(T1, "grp_main")] = ("Main gate", "active")
        self.repo.groups[(T1, "grp_off")] = ("Annex", "deactivated")
        self.repo.groups[(T2, "grp_main")] = ("Their gate", "active")
        self.pipeline = StandInPipeline(self.repo) if pipeline else None
        unit = OneUnit(self.repo)
        photos = EmployeePhotoService(unit, lambda s: self.repo, lambda: self.pipeline, self.audit)
        guard = IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), self.clock))

        async def principal_of(request: Request) -> Principal:
            who = PEOPLE.get(request.headers.get("X-Test-User", ""))
            if who is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id="u-" + request.headers["X-Test-User"], tenant_id=None if who[1] is None else str(who[1]), role=who[0])

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_employees_router(EmployeeConsoleService(unit, lambda s: self.repo, self.audit), principal_of, photos, guard))
        self.n = 0

    def call(self, method, path="", who=None, json=None, key="auto"):
        headers = {} if who is None else {"X-Test-User": who}
        if key == "auto":
            self.n += 1
            key = f"key-{self.n:04d}-abcdefgh"
        if key is not None:
            headers["Idempotency-Key"] = key

        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://t") as c:
                return await c.request(method, "/admin/v1/employees" + path, headers=headers, json=json)

        return asyncio.run(go())

    def enrol(self, who="admin", **over):
        body = {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main", "custom_details": "Day shift", "image": PHOTO, **over}
        return self.call("POST", "", who, body)


class TestEnrol:
    def test_an_administrator_enrols_one_employee_with_a_photo(self):
        """@tc TC-TEN03-001-J10"""
        k = Kit()
        r = k.enrol()
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert body["employee_id"] == "E-2001" and body["name"] == "Dev Patel" and body["group_name"] == "Main gate" and body["custom_details"] == "Day shift"
        assert body["active"] is True and body["has_face_data"] is True
        assert PHOTO not in r.text
        cmd = k.pipeline.commands[0]
        assert (cmd.tenant_id, cmd.external_user_id, cmd.group_id, cmd.photos, cmd.ir_image, cmd.challenge_id) == (str(T1), "E-2001", "grp_main", (PHOTO,), None, None)

    def test_the_audit_names_the_person_and_the_fields_and_never_the_photo_or_the_name(self):
        """@tc TC-TEN03-001-S10"""
        k = Kit()
        r = k.enrol()
        entry = k.audit.entries[-1]
        assert entry["details"] == {"event": "employee_enrolled", "fields": ["employee_id", "name", "group_id", "photo"]}
        assert entry["target"] == r.json()["id"] and entry["tenant_id"] == T1
        assert PHOTO not in str(entry) and "Dev Patel" not in str(entry) and "Day shift" not in str(entry)

    def test_the_tenant_comes_from_the_session_never_from_the_body(self):
        """@tc TC-TEN03-001-S11"""
        k = Kit()
        assert k.enrol(tenant_id=str(T2)).status_code == 400
        assert k.pipeline.commands == []
        k2 = Kit()
        assert k2.enrol("other_admin").status_code == 201
        assert k2.pipeline.commands[0].tenant_id == str(T2)

    def test_the_same_key_and_body_twice_gives_the_first_answer_and_one_employee(self):
        """@tc TC-TEN03-001-J11"""
        k = Kit()
        one = k.call("POST", "", "admin", {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main", "image": PHOTO}, key="same-key-0001-abcd")
        two = k.call("POST", "", "admin", {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main", "image": PHOTO}, key="same-key-0001-abcd")
        assert one.status_code == 201 and two.status_code == 201 and one.json() == two.json()
        assert len(k.pipeline.commands) == 1 and len(k.audit.entries) == 1

    def test_no_idempotency_key_is_400_and_nothing_runs(self):
        """@tc TC-TEN03-001-S12"""
        k = Kit()
        r = k.call("POST", "", "admin", {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main", "image": PHOTO}, key=None)
        assert r.status_code == 400 and k.pipeline.commands == []

    def test_the_same_employee_id_in_the_group_is_409_and_another_group_may_reuse_it(self):
        """@tc TC-TEN03-001-J12"""
        k = Kit()
        k.repo.put(T1, "E-2001", "Someone", "grp_main")
        r = k.enrol()
        assert r.status_code == 409 and "duplicate_id" in r.text and k.pipeline.commands == []
        k.repo.groups[(T1, "grp_two")] = ("Back office", "active")
        assert k.enrol(group_id="grp_two").status_code == 201

    def test_the_group_must_be_an_active_group_of_the_tenant(self):
        """@tc TC-TEN03-001-J13"""
        k = Kit()
        for group in ("grp_off", "grp_unknown", "grp_x y", ""):
            r = k.enrol(group_id=group)
            assert r.status_code == 400, group
        assert k.pipeline.commands == []

    def test_bad_values_are_400_naming_the_field_and_nothing_runs(self):
        """@tc TC-TEN03-001-S13"""
        k = Kit()
        bad = [("employee_id", "<script>"), ("employee_id", "-lead"), ("employee_id", "x" * 65), ("name", "<b>x</b>"), ("name", "   "), ("name", "a\nb"),
               ("custom_details", "x\x00y"), ("custom_details", "<i>"), ("custom_details", "x" * 501)]
        for field, value in bad:
            r = k.enrol(**{field: value})
            assert r.status_code == 400, (field, value)
        assert k.pipeline.commands == []

    def test_a_photo_that_is_not_plain_base64_is_400_and_never_opened(self):
        """@tc TC-TEN03-001-S14"""
        k = Kit()
        for image in ("http://169.254.169.254/x.jpg", "data:image/jpeg;base64," + PHOTO, "file:///etc/passwd", "abc", PHOTO[:-1], "not base64!!", "ab cd", ""):
            assert k.enrol(image=image).status_code == 400, image
        assert k.enrol(image=123).status_code == 400
        assert k.pipeline.commands == []

    def test_a_photo_over_5_mb_is_400(self):
        """@tc TC-TEN03-001-S15"""
        k = Kit()
        big = base64.b64encode(b"a" * (5 * 1024 * 1024 + 3)).decode()
        assert k.enrol(image=big).status_code == 400 and k.pipeline.commands == []

    def test_unknown_fields_and_a_missing_photo_are_refused(self):
        """@tc TC-TEN03-001-S16"""
        k = Kit()
        assert k.enrol(has_face_data=True).status_code == 400
        assert k.enrol(embedding=[0.1]).status_code == 400
        body = {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main"}
        assert k.call("POST", "", "admin", body).status_code == 400

    def test_a_viewer_a_platform_person_and_no_sign_in_are_refused_before_anything_runs(self):
        """@tc TC-TEN03-001-S17"""
        k = Kit()
        assert k.enrol("viewer").status_code == 403
        assert k.enrol("super").status_code == 403
        assert k.call("POST", "", None, {"employee_id": "E-2001", "name": "Dev Patel", "group_id": "grp_main", "image": PHOTO}).status_code == 401
        assert k.pipeline.commands == [] and k.audit.entries == []

    def test_a_refused_photo_stores_nothing_and_says_why(self):
        """@tc TC-TEN03-001-J14"""
        k = Kit()
        k.pipeline.refuse = "FACE_TOO_SMALL"
        r = k.enrol()
        assert r.status_code == 422 and r.json()["error"]["code"] == "FACE_TOO_SMALL" and "Take a new photo" in r.text
        assert k.repo.rows == {} and k.audit.entries == [] and PHOTO not in r.text
        k.pipeline.refuse = None
        assert k.enrol().status_code == 201  # the same ID is free again

    def test_no_pipeline_installed_is_503_and_nothing_is_written(self):
        """@tc TC-TEN03-001-S18"""
        k = Kit(pipeline=False)
        r = k.enrol()
        assert r.status_code == 503 and k.repo.rows == {} and k.audit.entries == []

    def test_the_new_employee_is_in_the_list_with_face_data(self):
        """@tc TC-TEN03-005-J10"""
        k = Kit()
        k.enrol()
        r = k.call("GET", "", "admin")
        assert [(i["employee_id"], i["has_face_data"]) for i in r.json()["items"]] == [("E-2001", True)]
        assert k.call("GET", "", "other_admin").json()["items"] == []


class TestReplace:
    def seeded(self, **over):
        k = Kit()
        a = k.repo.put(T1, "E-1001", "Asha Rao", "grp_main", details="Night shift", **over)
        return k, a

    def replace(self, k, row, who="admin", image=PHOTO, key="auto", **extra):
        return k.call("PUT", f"/{row.id}/photo", who, {"image": image, **extra}, key=key)

    def test_an_administrator_replaces_a_photo_and_the_details_are_kept(self):
        """@tc TC-TEN03-002-J10"""
        k, a = self.seeded()
        r = self.replace(k, a)
        assert r.status_code == 200 and r.json()["employee_id"] == "E-1001" and r.json()["name"] == "Asha Rao" and r.json()["custom_details"] == "Night shift"
        cmd = k.pipeline.commands[0]
        assert (cmd.external_user_id, cmd.full_name, cmd.group_id, cmd.metadata, cmd.photos) == ("E-1001", "Asha Rao", "grp_main", {"custom_details": "Night shift"}, (PHOTO,))
        assert PHOTO not in r.text and k.audit.entries[-1]["details"] == {"event": "employee_photo_replaced", "fields": ["photo"]} and k.audit.entries[-1]["target"] == a.id

    def test_other_details_written_by_a_terminal_are_passed_on_so_they_are_not_lost(self):
        """@tc TC-TEN03-002-J11"""
        k, a = self.seeded()
        k.repo.extra_attributes = {(T1, a.id): {"badge": "B-77"}}
        assert self.replace(k, a).status_code == 200
        assert k.pipeline.commands[0].metadata == {"badge": "B-77", "custom_details": "Night shift"}

    def test_a_refused_photo_keeps_the_old_face_and_audits_nothing(self):
        """@tc TC-TEN03-002-J12"""
        k, a = self.seeded()
        k.pipeline.refuse = "SPOOF_DETECTED_PASSIVE_PAD"
        r = self.replace(k, a)
        assert r.status_code == 422 and r.json()["error"]["code"] == "SPOOF_DETECTED_PASSIVE_PAD"
        assert k.repo.rows[(T1, a.id)] == a and k.audit.entries == []

    def test_a_deactivated_employee_is_409_and_nothing_runs(self):
        """@tc TC-TEN03-002-J13"""
        k, a = self.seeded(active=False)
        r = self.replace(k, a)
        assert r.status_code == 409 and "deactivated" in r.text and k.pipeline.commands == []

    def test_another_tenants_employee_and_an_unknown_one_give_the_same_404(self):
        """@tc TC-TEN03-002-S10"""
        k, a = self.seeded()
        mine = self.replace(k, a, "other_admin")
        unknown = self.replace(k, a.__class__(**{**a.__dict__, "id": str(uuid.uuid4())}))
        assert mine.status_code == 404 and unknown.status_code == 404 and mine.json()["error"]["code"] == unknown.json()["error"]["code"]
        assert k.pipeline.commands == []

    def test_a_viewer_and_a_platform_person_are_refused(self):
        """@tc TC-TEN03-002-S11"""
        k, a = self.seeded()
        assert self.replace(k, a, "viewer").status_code == 403
        assert self.replace(k, a, "super").status_code == 403
        assert k.pipeline.commands == []

    def test_a_bad_photo_a_bad_path_and_extra_fields_are_400(self):
        """@tc TC-TEN03-002-S12"""
        k, a = self.seeded()
        assert self.replace(k, a, image="http://x/y.jpg").status_code == 400
        assert self.replace(k, a, group_id="grp_other").status_code == 400
        assert k.call("PUT", "/not-a-uuid/photo", "admin", {"image": PHOTO}).status_code in (400, 404, 422)
        assert k.pipeline.commands == []

    def test_no_idempotency_key_is_400(self):
        """@tc TC-TEN03-002-S13"""
        k, a = self.seeded()
        assert self.replace(k, a, key=None).status_code == 400 and k.pipeline.commands == []

    def test_the_same_key_twice_runs_once(self):
        """@tc TC-TEN03-002-J14"""
        k, a = self.seeded()
        one, two = self.replace(k, a, key="rep-key-0001-abcd"), self.replace(k, a, key="rep-key-0001-abcd")
        assert one.status_code == 200 and one.json() == two.json() and len(k.pipeline.commands) == 1

    def test_no_pipeline_is_503(self):
        """@tc TC-TEN03-002-S14"""
        k = Kit(pipeline=False)
        a = k.repo.put(T1, "E-1001", "Asha Rao", "grp_main")
        assert self.replace(k, a).status_code == 503
