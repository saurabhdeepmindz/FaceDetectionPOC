"""
@file     apps/admin_api/routers/bulk_uploads/test_bulk_uploads_router.py
@module   Admin API
@description
  Tests of the bulk upload routes and of the worker that runs the jobs.
  In plain words: the list is checked row by row into a report; photos are sealed and gone once their row is done; one bad photo never stops the job; with no pipeline the job stays queued; another tenant's job is the same 404 as an unknown one.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-07
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import asyncio
import base64
import uuid

import httpx
from fastapi import FastAPI, Request
from pydantic import SecretStr

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.bulk_uploads import build_bulk_uploads_router
from config.security_settings import SecuritySettings
from libs.bulk_upload import BulkEnrolWorker, BulkUploadService
from libs.bulk_upload.repositories.upload_job.fakes import MemoryUploadJobRepository
from libs.common import FakeClock, Principal, SecretCipherService, UnauthorizedException
from libs.database import IdempotencyGuard, IdempotencyService
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.pipeline import PhotoRejectedException
from tests.security.helpers.memory_key_repository import AuditCollector

T1 = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
T2 = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")
PEOPLE = {"admin": (20001, T1), "other_admin": (20001, T2), "viewer": (20002, T1), "super": (10001, None)}
KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
SETTINGS = SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY), audit_hmac_key=SecretStr("a-long-audit-key-" + "x" * 20))
GROUPS = [("grp_main", "Main gate", "active"), ("grp_back", "Back Office", "active"), ("grp_off", "Annex", "deactivated")]


def photo(label: str) -> str:
    return base64.b64encode(f"photo-bytes-{label}".encode()).decode()


def csv_of(*rows: str) -> str:
    return "employee_id,name,group\n" + "\n".join(rows) + "\n"


class OneUnit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Pipeline:
    def __init__(self):
        self.commands, self.refuse, self.boom = [], {}, set()

    async def enroll(self, command):
        self.commands.append(command)
        if command.external_user_id in self.boom:
            raise RuntimeError("model crashed with " + command.photos[0])
        if command.external_user_id in self.refuse:
            raise PhotoRejectedException(self.refuse[command.external_user_id], "Photo refused", "Take a new photo facing the camera.")
        return {"enrolled": True}


class Kit:
    def __init__(self, with_pipeline=True):
        self.repo, self.audit, self.clock = MemoryUploadJobRepository(), AuditCollector(), FakeClock()
        self.repo.groups_of[T1] = list(GROUPS)
        self.repo.groups_of[T2] = [("grp_main", "Their gate", "active")]
        self.pipeline = Pipeline() if with_pipeline else None
        cipher = SecretCipherService(SETTINGS)
        service = BulkUploadService(OneUnit(), lambda s: self.repo, cipher, self.audit)
        self.worker = BulkEnrolWorker(OneUnit(), lambda s: self.repo, self.repo, lambda: self.pipeline, cipher, self.audit)
        guard = IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), self.clock))

        async def principal_of(request: Request) -> Principal:
            who = PEOPLE.get(request.headers.get("X-Test-User", ""))
            if who is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id="u-" + request.headers["X-Test-User"], tenant_id=None if who[1] is None else str(who[1]), role=who[0])

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_bulk_uploads_router(service, principal_of, guard))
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
                return await c.request(method, "/admin/v1/bulk-uploads" + path, headers=headers, json=json)

        return asyncio.run(go())

    def start(self, list_csv, files=None, who="admin", key="auto"):
        files = files if files is not None else {}
        body = {"list_csv": list_csv, "photos": [{"name": n, "image": i} for n, i in files.items()]}
        return self.call("POST", "", who, body, key)

    def drain(self):
        async def go():
            n = 0
            while await self.worker.run_once():
                n += 1
            return n

        return asyncio.run(go())

    def read(self, job_id, who="admin"):
        return self.call("GET", f"/{job_id}", who)


def three():
    k = Kit()
    r = k.start(csv_of("E-1,Asha Rao,Main gate", "E-2,Bilal Khan,grp_back", "E-3,Chitra Menon,back office"), {"E-1.jpg": photo("1"), "E-2.png": photo("2"), "E-3.JPG": photo("3")})
    return k, r


class TestStart:
    def test_a_list_and_its_photos_make_one_queued_job_and_the_photos_are_sealed(self):
        """@tc TC-TEN03-003-J10"""
        k, r = three()
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert set(body) == {"job_id", "state", "total", "processed", "accepted", "refused"}
        assert (body["state"], body["total"], body["processed"], body["refused"]) == ("queued", 3, 0, 0)
        assert len(k.repo.slots) == 3
        for sealed in k.repo.slots.values():
            assert sealed.startswith("v1.") and photo("1") not in sealed and "photo-bytes" not in sealed
        entry = k.audit.entries[-1]
        assert entry["details"] == {"event": "bulk_upload_started", "total": 3, "refused_at_start": 0} and entry["target"] == body["job_id"]

    def test_the_group_may_be_named_by_id_or_by_name_ignoring_case_and_spaces(self):
        """@tc TC-TEN03-003-J11"""
        k, _ = three()
        report = k.read(next(iter(k.repo.jobs))[1]).json()["rows"]
        assert [r["result"] for r in report] == ["pending", "pending", "pending"]
        assert {r.group_id for r in asyncio.run(k.repo.rows(T1, next(iter(k.repo.jobs))[1]))} == {"grp_main", "grp_back"}

    def test_every_row_problem_goes_to_the_report_and_the_good_rows_still_run(self):
        """@tc TC-TEN03-003-J12"""
        k = Kit()
        k.repo.people[T1] = {("grp_main", "E-6")}
        rows = ["E-1,Asha Rao,Main gate", "bad id!,Bilal,Main gate", "E-3,=HYPERLINK(x),Main gate", "E-4,Dev,Nowhere", "E-5,Esha,Annex", "E-1,Asha Again,Main gate", "E-6,Existing,Main gate", "E-7,No Photo,Main gate", "E-8,Short"]
        r = k.start(csv_of(*rows), {"E-1.jpg": photo("1"), "E-3.jpg": photo("3"), "E-4.jpg": photo("4"), "E-6.jpg": photo("6"), "E-9.jpg": photo("9")})
        assert r.status_code == 201 and r.json()["total"] == 10 and r.json()["refused"] == 9 and r.json()["processed"] == 9
        report = {x["row_no"]: x for x in k.read(r.json()["job_id"]).json()["rows"]}
        assert report[1]["result"] == "pending"
        assert [report[i]["reason_code"] for i in range(2, 10)] == ["LIST_ROW_INVALID", "LIST_ROW_INVALID", "GROUP_NOT_FOUND", "GROUP_NOT_FOUND", "DUPLICATE_IN_LIST", "DUPLICATE_ID", "NO_PHOTO", "LIST_ROW_INVALID"]
        assert report[10]["reason_code"] == "PHOTO_WITHOUT_ROW" and report[10]["employee_id"] == "E-9"
        assert "=HYPERLINK" not in str(report) and "photo-bytes" not in str(report)
        assert all(x["hint"] for x in report.values() if x["result"] == "refused")
        assert k.audit.entries[-1]["details"]["refused_at_start"] == 9
        k.drain()
        after = k.read(r.json()["job_id"]).json()
        assert (after["state"], after["total"], after["processed"], after["accepted"], after["refused"]) == ("done", 10, 10, 1, 9)

    def test_more_than_500_photos_is_refused_and_no_job_is_made(self):
        """@tc TC-TEN03-003-S10"""
        k = Kit()
        files = {f"E-{i}.jpg": photo(str(i)) for i in range(501)}
        r = k.start(csv_of("E-1,Asha,Main gate"), files)
        assert r.status_code == 400 and r.json()["error"]["code"] == "TOO_MANY_PHOTOS" and k.repo.jobs == {} and k.audit.entries == []
        assert k.start(csv_of("E-1,Asha,Main gate"), {f"E-{i}.jpg": photo(str(i)) for i in range(500)}).status_code == 201

    def test_a_bad_list_or_a_bad_photo_refuses_the_whole_call(self):
        """@tc TC-TEN03-003-S11"""
        k = Kit()
        good = {"E-1.jpg": photo("1")}
        bad_lists = ["", "   ", "id,name,group\nE-1,Asha,Main gate\n", "employee_id,name,group\n", "employee_id,name,group\nE-1,As\x07ha,Main gate\n", "employee_id,name,group\n" + "E-1,A,Main gate\n" * 501]
        for text in bad_lists:
            assert k.start(text, good).status_code == 400, repr(text[:30])
        ok = csv_of("E-1,Asha,Main gate")
        for files in ({"E-1.gif": photo("1")}, {"../E-1.jpg": photo("1")}, {"E-1.jpg": "http://169.254.169.254/x"}, {"E-1.jpg": "data:image/jpeg;base64," + photo("1")}, {"E-1.jpg": "not base64!!"}, {"E-1.jpg": ""}):
            assert k.start(ok, files).status_code == 400, files
        dup = k.call("POST", "", "admin", {"list_csv": ok, "photos": [{"name": "E-1.jpg", "image": photo("1")}, {"name": "E-1.png", "image": photo("2")}]})
        assert dup.status_code == 400
        assert k.call("POST", "", "admin", {"list_csv": ok, "photos": [], "tenant_id": str(T2)}).status_code == 400
        assert k.repo.jobs == {} and k.audit.entries == []

    def test_a_list_with_windows_line_ends_a_byte_order_mark_and_a_quoted_comma_is_read(self):
        """@tc TC-TEN03-003-J13"""
        k = Kit()
        text = "﻿Employee_ID, Name ,Group\r\nE-1,\"Rao, Asha\",Main gate\r\n\r\nE-2,Bilal Khan,grp_back\r\n"
        r = k.start(text, {"E-1.jpg": photo("1"), "E-2.jpg": photo("2")})
        assert r.status_code == 201 and r.json()["total"] == 2
        k.drain()
        assert k.pipeline.commands[0].full_name == "Rao, Asha"

    def test_no_idempotency_key_is_400_and_the_same_key_twice_makes_one_job(self):
        """@tc TC-TEN03-003-S12"""
        k = Kit()
        text, files = csv_of("E-1,Asha,Main gate"), {"E-1.jpg": photo("1")}
        assert k.start(text, files, key=None).status_code == 400 and k.repo.jobs == {}
        one, two = k.start(text, files, key="same-key-0001-abcd"), k.start(text, files, key="same-key-0001-abcd")
        assert one.status_code == 201 and one.json() == two.json() and len(k.repo.jobs) == 1 and len(k.audit.entries) == 1

    def test_a_viewer_a_platform_person_and_no_sign_in_are_refused(self):
        """@tc TC-TEN03-003-S13"""
        k = Kit()
        text = csv_of("E-1,Asha,Main gate")
        assert k.start(text, who="viewer").status_code == 403 and k.start(text, who="super").status_code == 403
        assert k.call("POST", "", None, {"list_csv": text, "photos": []}).status_code == 401
        assert k.repo.jobs == {}

    def test_a_list_with_no_row_that_can_run_is_done_at_once(self):
        """@tc TC-TEN03-003-J14"""
        k = Kit()
        r = k.start(csv_of("E-1,Asha,Nowhere"), {})
        assert r.json()["state"] == "done" and r.json()["refused"] == 1 and k.repo.slots == {}


class TestWorker:
    def test_the_worker_enrols_row_by_row_and_drops_each_photo(self):
        """@tc TC-TEN03-004-J10"""
        k, r = three()
        job = r.json()["job_id"]
        assert asyncio.run(k.worker.run_once()) is True
        mid = k.read(job).json()
        assert (mid["state"], mid["processed"], mid["accepted"]) == ("running", 1, 1) and len(k.repo.slots) == 2
        k.drain()
        done = k.read(job).json()
        assert (done["state"], done["processed"], done["accepted"], done["refused"]) == ("done", 3, 3, 0) and k.repo.slots == {}
        assert [(c.external_user_id, c.group_id, c.full_name) for c in k.pipeline.commands] == [("E-1", "grp_main", "Asha Rao"), ("E-2", "grp_back", "Bilal Khan"), ("E-3", "grp_back", "Chitra Menon")]
        assert [c.photos for c in k.pipeline.commands] == [(photo("1"),), (photo("2"),), (photo("3"),)] and all(c.tenant_id == str(T1) and c.ir_image is None for c in k.pipeline.commands)
        assert [x["result"] for x in done["rows"]] == ["accepted"] * 3
        assert k.audit.entries[-1]["details"] == {"event": "bulk_upload_finished", "total": 3, "accepted": 3, "refused": 0}
        assert sum(1 for e in k.audit.entries if e["details"]["event"] == "bulk_upload_finished") == 1

    def test_a_refused_photo_is_that_rows_result_and_the_job_goes_on(self):
        """@tc TC-TEN03-004-J11"""
        k, r = three()
        k.pipeline.refuse["E-2"] = "FACE_TOO_SMALL"
        k.drain()
        done = k.read(r.json()["job_id"]).json()
        assert (done["state"], done["accepted"], done["refused"]) == ("done", 2, 1)
        row = done["rows"][1]
        assert (row["result"], row["reason_code"], row["hint"]) == ("refused", "FACE_TOO_SMALL", "Take a new photo facing the camera.")
        assert k.repo.slots == {}

    def test_a_failing_photo_is_a_plain_refusal_that_never_shows_the_photo_or_the_error(self):
        """@tc TC-TEN03-004-S10"""
        k, r = three()
        k.pipeline.boom.add("E-1")
        k.drain()
        done = k.read(r.json()["job_id"]).json()
        assert done["rows"][0]["reason_code"] == "PROCESSING_FAILED" and (done["accepted"], done["refused"]) == (2, 1)
        assert "photo-bytes" not in str(done) and "model crashed" not in str(done)

    def test_with_no_pipeline_nothing_is_taken_and_the_job_stays_queued(self):
        """@tc TC-TEN03-004-J12"""
        k = Kit(with_pipeline=False)
        r = k.start(csv_of("E-1,Asha,Main gate"), {"E-1.jpg": photo("1")})
        assert k.drain() == 0
        job = k.read(r.json()["job_id"]).json()
        assert job["state"] == "queued" and job["processed"] == 0 and len(k.repo.slots) == 1
        k.pipeline = Pipeline()
        assert k.drain() == 1 and k.read(r.json()["job_id"]).json()["state"] == "done"

    def test_jobs_of_two_tenants_run_in_turn_and_each_report_is_its_own(self):
        """@tc TC-TEN03-004-S11"""
        k = Kit()
        a = k.start(csv_of("E-1,Asha,Main gate"), {"E-1.jpg": photo("1")}).json()["job_id"]
        b = k.start(csv_of("X-1,Xavier,Their gate"), {"X-1.jpg": photo("x")}, who="other_admin").json()["job_id"]
        k.drain()
        assert [c.tenant_id for c in k.pipeline.commands] == [str(T1), str(T2)]
        assert [r["employee_id"] for r in k.read(a).json()["rows"]] == ["E-1"] and [r["employee_id"] for r in k.read(b, "other_admin").json()["rows"]] == ["X-1"]

    def test_run_forever_stops_when_told_to(self):
        """@tc TC-TEN03-004-J13"""
        k, r = three()

        async def go():
            stop = asyncio.Event()
            task = asyncio.create_task(k.worker.run_forever(stop, idle_seconds=0.01))
            for _ in range(200):
                await asyncio.sleep(0.01)
                if k.repo.jobs[next(iter(k.repo.jobs))]["state"] == "done":
                    break
            stop.set()
            await asyncio.wait_for(task, 2)

        asyncio.run(go())
        assert k.read(r.json()["job_id"]).json()["state"] == "done"


class TestReadJob:
    def test_another_tenants_job_an_unknown_job_and_a_viewer_are_refused(self):
        """@tc TC-TEN03-004-S12"""
        k, r = three()
        job = r.json()["job_id"]
        other, unknown = k.read(job, "other_admin"), k.read(uuid.uuid4())
        assert other.status_code == 404 and unknown.status_code == 404 and other.json()["error"]["code"] == unknown.json()["error"]["code"] == "UPLOAD_JOB_NOT_FOUND"
        assert k.read(job, "viewer").status_code == 403 and k.read(job, "super").status_code == 403
        assert k.call("GET", f"/{job}", None).status_code == 401
        assert k.call("GET", "/not-an-id", "admin").status_code in (400, 422)

    def test_the_report_holds_only_id_name_result_reason_and_hint(self):
        """@tc TC-TEN03-004-J14"""
        k, r = three()
        k.drain()
        row = k.read(r.json()["job_id"]).json()["rows"][0]
        assert set(row) == {"row_no", "employee_id", "name", "result", "reason_code", "hint"}
