"""
@file     libs/telemetry/services/test_report_jobs.py
@module   Reports
@description
  Tests of the report jobs, links, schedules and the worker (R120), on a memory store and a fixed clock.
  In plain words: a report is asked for and built later; a finished one gives a ten-minute signed link that only works for its own tenant; schedules make jobs on time and never drift; a failed or oversized report is marked failed; old reports are emptied; another tenant's job is never seen.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-06
@owasp    A01 A03 A04 A09 AC-SEC-API-06-05 AC-SEC-API-06-06
"""
import asyncio
import uuid
from datetime import UTC, date, datetime, timedelta

import pytest

from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.telemetry import (
    ReportJobNotFoundException,
    ReportJobService,
    ReportWorkerService,
    SignedLinkService,
    TooManyReportJobsException,
    next_run,
)
from libs.telemetry.repositories.report_job.fakes import MemoryReportJobRepository

A, B = str(uuid.uuid4()), str(uuid.uuid4())
START = datetime(2026, 12, 11, 10, 0, tzinfo=UTC)  # 15:30 IST on 11 December
SECRET = b"s" * 32


class Unit:
    async def run(self, scope, steps):
        for step in steps:
            await step(None)


class Reports:
    """The report builder stand-in: checks the same things the real one does and returns a small CSV."""

    def __init__(self, fail=None, big=False):
        self.fail, self.big, self.built, self.args = fail, big, [], []

    def plan(self, actor, query):
        if int(actor.role) != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        if query.get("type") not in ("checks_by_day", "refusals_by_reason", "summary"):
            raise InvalidRequestException([("type", "invalid")])
        return query["type"], date.fromisoformat(query["from"]), date.fromisoformat(query["to"]), query.get("gate") or None

    async def gates(self, actor):
        return [{"id": "main", "name": "Main gate"}]

    async def build(self, actor, query, *, rate_limited=True, event="report_downloaded"):
        self.args.append((actor.tenant_id, str(actor.subject_id), rate_limited, event))
        if self.fail:
            raise self.fail
        text = "\ufeffPeriod,x\r\nMeasure,Value\r\nMatched,3\r\nRefused,1\r\n" + ("z" * 1_100_000 if self.big else "")
        self.built.append(query)
        return text, f"report-{query['type']}-{query['from']}-{query['to']}.csv"


def admin(tenant=A, who="user-1"):
    return Principal(kind="user", subject_id=who, tenant_id=tenant, role=int(RoleCode.TENANT_ADMIN))


def viewer():
    return Principal(kind="user", subject_id="v", tenant_id=A, role=int(RoleCode.VIEWER))


def make(reports=None):
    clock, audit = FakeClock(START), []

    async def record(actor, tenant, event, details):
        audit.append((event, str(tenant), details))

    store, reports = MemoryReportJobRepository(clock), reports or Reports()
    service = ReportJobService(Unit(), store, reports, SignedLinkService(SECRET, clock), record, clock)
    worker = ReportWorkerService(Unit(), store, store, reports, record, clock)
    return service, worker, store, clock, audit, reports


def go(c):
    return asyncio.run(c)


QUERY = {"type": "checks_by_day", "from": "2026-12-01", "to": "2026-12-07", "gate": None}


class TestRequestAndBuild:
    def test_a_request_is_queued_then_built_then_done_with_a_file_name_and_a_week_to_fetch(self):
        """@tc TC-API06-013-J01"""
        s, w, store, clock, audit, reports = make()
        job = go(s.request(admin(), QUERY))
        assert job["state"] == "queued" and job["from"] == "2026-12-01" and job["scheduled"] is False
        assert go(w.run_once()) is True
        done = go(s.job(admin(), job["id"]))
        assert done["state"] == "done" and done["rows"] == 2 and done["expires_at"].startswith("2026-12-18")
        assert reports.args[0] == (A, "user-1", False, "report_job_built")  # built for the asker, without the per-minute limit, recorded as a job
        assert [e[0] for e in audit] == ["report_job_requested"]
        assert go(w.run_once()) is False

    def test_only_the_tenant_administrator_may_ask_and_a_bad_request_is_refused(self):
        """@tc TC-API06-013-S01"""
        s, *_ = make()
        with pytest.raises(ForbiddenException):
            go(s.request(viewer(), QUERY))
        with pytest.raises(InvalidRequestException):
            go(s.request(admin(), {**QUERY, "type": "secrets"}))
        with pytest.raises(InvalidRequestException):
            go(s.request(admin(), {**QUERY, "gate": "nowhere"}))

    def test_at_most_three_reports_wait_at_once(self):
        """@tc TC-API06-013-S02"""
        s, w, *_ = make()
        for _ in range(3):
            go(s.request(admin(), QUERY))
        with pytest.raises(TooManyReportJobsException):
            go(s.request(admin(), QUERY))
        go(w.run_once())
        assert go(s.request(admin(), QUERY))["state"] == "queued"  # one finished: there is room

    def test_a_refused_report_is_failed_with_its_code_and_a_crash_with_a_plain_code(self):
        """@tc TC-API06-013-J02"""
        s, w, *_ = make(Reports(fail=InvalidRequestException([("gate", "unknown")])))
        job = go(s.request(admin(), QUERY))
        go(w.run_once())
        failed = go(s.job(admin(), job["id"]))
        assert failed["state"] == "failed" and failed["failure"] == "INVALID_REQUEST"
        s, w, *_ = make(Reports(fail=RuntimeError("secret detail")))
        job = go(s.request(admin(), QUERY))
        go(w.run_once())
        assert go(s.job(admin(), job["id"]))["failure"] == "REPORT_FAILED"

    def test_an_oversized_report_fails_instead_of_filling_the_table(self):
        """@tc TC-API06-013-J03"""
        s, w, *_ = make(Reports(big=True))
        job = go(s.request(admin(), QUERY))
        go(w.run_once())
        assert go(s.job(admin(), job["id"]))["failure"] == "REPORT_TOO_LARGE"

    def test_the_list_shows_only_the_tenants_own_newest_first(self):
        """@tc TC-API06-013-S03"""
        s, w, store, clock, *_ = make()
        mine = go(s.request(admin(), QUERY))
        clock.advance(minutes=1)
        later = go(s.request(admin(), QUERY))
        go(s.request(admin(B, "other"), QUERY))
        listed = go(s.jobs(admin()))
        assert [j["id"] for j in listed] == [later["id"], mine["id"]]
        with pytest.raises(ReportJobNotFoundException):
            go(s.job(admin(B, "other"), mine["id"]))
        with pytest.raises(ReportJobNotFoundException):
            go(s.job(admin(), "not-an-id"))


class TestLinks:
    def finished(self):
        s, w, store, clock, audit, reports = make()
        job = go(s.request(admin(), QUERY))
        go(w.run_once())
        return s, store, clock, audit, job

    def test_a_finished_report_gives_a_link_that_downloads_it_and_both_are_recorded(self):
        """@tc TC-API06-013-J04"""
        s, store, clock, audit, job = self.finished()
        link = go(s.link(admin(), job["id"]))
        assert link["expires_in_seconds"] == 600 and link["download_path"].startswith("/admin/v1/reports/download?token=")
        text, name = go(s.download(link["download_path"].split("token=", 1)[1]))
        assert text.startswith("\ufeffPeriod") and name.endswith(".csv")
        assert [e[0] for e in audit][-2:] == ["report_link_issued", "report_link_downloaded"]

    def test_the_link_stops_after_ten_minutes(self):
        """@tc TC-API06-013-S04"""
        s, store, clock, audit, job = self.finished()
        token = go(s.link(admin(), job["id"]))["download_path"].split("token=", 1)[1]
        clock.advance(minutes=9, seconds=59)
        assert go(s.download(token))
        clock.advance(seconds=2)
        with pytest.raises(ReportJobNotFoundException):
            go(s.download(token))

    def test_a_changed_or_foreign_or_empty_token_is_the_same_404(self):
        """@tc TC-API06-013-S05"""
        s, store, clock, audit, job = self.finished()
        token = go(s.link(admin(), job["id"]))["download_path"].split("token=", 1)[1]
        for bad in (token[:-1] + ("0" if token[-1] != "0" else "1"), "x" * 60, "", None, token + "x", "a.b"):
            with pytest.raises(ReportJobNotFoundException):
                go(s.download(bad))
        other = SignedLinkService(b"t" * 32, clock)
        with pytest.raises(ReportJobNotFoundException):
            go(s.download(other.issue(uuid.UUID(A), uuid.UUID(job["id"]))[0]))  # signed with another key

    def test_another_tenants_link_for_this_job_finds_nothing(self):
        """@tc TC-API06-013-S06"""
        s, store, clock, audit, job = self.finished()
        forged = SignedLinkService(SECRET, clock).issue(uuid.UUID(B), uuid.UUID(job["id"]))[0]  # a good signature, but the job is not tenant B's
        with pytest.raises(ReportJobNotFoundException):
            go(s.download(forged))
        with pytest.raises(ReportJobNotFoundException):
            go(s.link(admin(B, "other"), job["id"]))

    def test_a_link_for_a_job_that_is_not_done_or_has_expired_is_refused(self):
        """@tc TC-API06-013-S07"""
        s, w, store, clock, audit, reports = make()
        waiting = go(s.request(admin(), QUERY))
        with pytest.raises(ReportJobNotFoundException):
            go(s.link(admin(), waiting["id"]))
        go(w.run_once())
        token = go(s.link(admin(), waiting["id"]))["download_path"].split("token=", 1)[1]
        clock.advance(days=8)
        go(w.run_once())
        with pytest.raises(ReportJobNotFoundException):
            go(s.download(token))
        assert go(s.job(admin(), waiting["id"]))["state"] == "expired" and store.jobs[uuid.UUID(waiting["id"])]["content"] is None

    def test_the_signing_secret_must_be_long_enough_and_the_audit_key_itself_never_signs(self):
        """@tc TC-API06-013-S08"""
        with pytest.raises(ValueError):
            SignedLinkService(b"short")
        import hashlib
        import hmac as hm

        clock = FakeClock(START)
        token = SignedLinkService(SECRET, clock).issue(uuid.UUID(A), uuid.uuid4())[0]
        body_part = token.split(".")[0]
        import base64

        body = base64.urlsafe_b64decode(body_part + "=" * (-len(body_part) % 4))
        assert token.split(".")[1] != hm.new(SECRET, body, hashlib.sha256).hexdigest()


class TestSchedules:
    def test_a_schedule_starts_at_the_next_two_in_the_morning_ist_and_makes_a_job_for_the_last_days(self):
        """@tc TC-API06-013-J05"""
        s, w, store, clock, audit, reports = make()
        sch = go(s.add_schedule(admin(), {"type": "summary", "every": "daily", "days": 7}))
        assert sch["next_run"].startswith("2026-12-12T02:00:00+05:30")
        assert go(w.run_once()) is False  # not due yet
        clock.advance(hours=12)  # 03:30 IST on 12 December
        assert go(w.run_once()) is True
        job = go(s.jobs(admin()))[0]
        assert job["scheduled"] is True and job["from"] == "2026-12-05" and job["to"] == "2026-12-11" and job["state"] == "done"
        assert reports.args[0][1].startswith("schedule:")
        assert go(s.schedules(admin()))[0]["next_run"].startswith("2026-12-13T02:00:00+05:30")

    def test_a_late_worker_makes_one_job_and_skips_forward_without_a_burst_of_catch_up_jobs(self):
        """@tc TC-API06-013-J06"""
        s, w, store, clock, audit, reports = make()
        go(s.add_schedule(admin(), {"type": "summary", "every": "daily", "days": 3}))
        clock.advance(days=5)
        go(w.run_once())
        assert len(go(s.jobs(admin()))) == 1
        assert go(s.schedules(admin()))[0]["next_run"].startswith("2026-12-17T02:00:00+05:30")

    @pytest.mark.parametrize("every,expected", [("daily", "2026-12-12"), ("weekly", "2026-12-18"), ("monthly", "2027-01-11")])
    def test_the_rhythm_is_daily_weekly_or_monthly_from_the_last_run(self, every, expected):
        """@tc TC-API06-013-J07"""
        from libs.telemetry.services.report_service import IST

        previous = datetime(2026, 12, 11, 2, 0, tzinfo=IST)
        got = next_run(datetime(2026, 12, 11, 5, 0, tzinfo=UTC), every, previous)
        assert got.astimezone(IST).date().isoformat() == expected and (got.hour, got.minute) == (2, 0)

    def test_a_bad_schedule_is_refused_naming_the_fields_and_only_five_are_allowed(self):
        """@tc TC-API06-013-S09"""
        s, *_ = make()
        with pytest.raises(InvalidRequestException) as caught:
            go(s.add_schedule(admin(), {"type": "x", "every": "hourly", "days": 40}))
        assert {i["field"] for i in caught.value.issues} == {"type", "every", "days"}
        for bad in (0, 32, True, "7", None):
            with pytest.raises(InvalidRequestException):
                go(s.add_schedule(admin(), {"type": "summary", "every": "daily", "days": bad}))
        for _ in range(5):
            go(s.add_schedule(admin(), {"type": "summary", "every": "daily", "days": 7}))
        with pytest.raises(TooManyReportJobsException):
            go(s.add_schedule(admin(), {"type": "summary", "every": "daily", "days": 7}))
        go(s.add_schedule(admin(B, "other"), {"type": "summary", "every": "daily", "days": 7}))  # the limit is per tenant

    def test_a_schedule_is_removed_only_by_its_own_tenant_and_the_removal_is_recorded(self):
        """@tc TC-API06-013-S10"""
        s, w, store, clock, audit, reports = make()
        sch = go(s.add_schedule(admin(), {"type": "summary", "every": "weekly", "days": 7}))
        with pytest.raises(ReportJobNotFoundException):
            go(s.remove_schedule(admin(B, "other"), sch["id"]))
        go(s.remove_schedule(admin(), sch["id"]))
        assert go(s.schedules(admin())) == [] and audit[-1][0] == "report_schedule_removed"
        with pytest.raises(ReportJobNotFoundException):
            go(s.remove_schedule(admin(), sch["id"]))

    def test_a_viewer_cannot_touch_schedules_or_jobs(self):
        """@tc TC-API06-013-S11"""
        s, *_ = make()
        for call in (lambda: s.jobs(viewer()), lambda: s.schedules(viewer()), lambda: s.add_schedule(viewer(), {"type": "summary", "every": "daily", "days": 1}),
                     lambda: s.link(viewer(), str(uuid.uuid4())), lambda: s.remove_schedule(viewer(), str(uuid.uuid4()))):
            with pytest.raises(ForbiddenException):
                go(call())
