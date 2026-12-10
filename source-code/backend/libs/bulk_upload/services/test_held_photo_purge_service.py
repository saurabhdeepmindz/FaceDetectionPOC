"""
@file     libs/bulk_upload/services/test_held_photo_purge_service.py
@module   Bulk upload
@description  Tests of the purge of held photos: age, rows refused with the reason, photos deleted, job closed, audit, no touch of fresh or finished jobs.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-006
@subtask  ST-API07-006-BE-02
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

import pytest

from libs.bulk_upload import HeldPhotoPurgeService
from libs.bulk_upload.repositories.upload_job.contract import NewRow
from libs.bulk_upload.repositories.upload_job.fakes import MemoryUploadJobRepository
from libs.common import FakeClock

NOW = datetime(2026, 12, 10, 12, tzinfo=UTC)
TENANT = uuid.uuid4()


class Unit:
    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **kw):
        self.rows.append(kw)


def make(days=7):
    repo, audit, unit = MemoryUploadJobRepository(), Audit(), Unit()
    return HeldPhotoPurgeService(unit, lambda session: repo, repo, audit, FakeClock(NOW), days), repo, audit, unit


def job(repo, age_days, rows=2):
    job_id = uuid.uuid4()
    asyncio.run(repo.create(TENANT, job_id, "u-1", [NewRow(n, f"E{n}", "Name", "grp_a", "pending", None, None, f"sealed-{n}") for n in range(1, rows + 1)]))
    repo.jobs[(TENANT, job_id)]["created"] = NOW - timedelta(days=age_days)
    return job_id


class TestHeldPhotoPurge:
    def test_an_old_unfinished_job_loses_its_photos_and_its_rows_say_why(self):
        """@tc TC-API07-006-P01"""
        svc, repo, audit, unit = make()
        old = job(repo, 8)
        assert asyncio.run(svc.run()) == 2
        assert not [k for k in repo.slots if k[1] == old]
        rows = asyncio.run(repo.rows(TENANT, old))
        assert {r.result for r in rows} == {"refused"} and {r.reason_code for r in rows} == {"UPLOAD_EXPIRED"} and "Upload this person again" in rows[0].hint
        view = asyncio.run(repo.get(TENANT, old))
        assert (view.state, view.processed, view.refused) == ("done", 2, 2)
        assert audit.rows[0]["details"] == {"event": "held_photos_purged", "rows": 2, "older_than_days": 7}
        assert unit.scopes[0].tenant_id == str(TENANT)

    def test_a_fresh_job_and_a_finished_job_are_left_alone(self):
        """@tc TC-API07-006-P02"""
        svc, repo, audit, _ = make()
        fresh = job(repo, 6)
        done = job(repo, 30)
        asyncio.run(repo.finish_row(TENANT, done, 1, "accepted", None, None))
        asyncio.run(repo.finish_row(TENANT, done, 2, "accepted", None, None))
        assert asyncio.run(svc.run()) == 0
        assert len([k for k in repo.slots if k[1] == fresh]) == 2 and audit.rows == []

    def test_a_job_with_one_row_done_keeps_that_result_and_refuses_only_the_waiting_row(self):
        """@tc TC-API07-006-P03"""
        svc, repo, _, _ = make()
        old = job(repo, 9)
        asyncio.run(repo.finish_row(TENANT, old, 1, "accepted", None, None))
        assert asyncio.run(svc.run()) == 1
        rows = {r.row_no: r.result for r in asyncio.run(repo.rows(TENANT, old))}
        assert rows == {1: "accepted", 2: "refused"}
        view = asyncio.run(repo.get(TENANT, old))
        assert (view.accepted, view.refused, view.processed) == (1, 1, 2)

    def test_a_second_pass_finds_nothing(self):
        """@tc TC-API07-006-P04"""
        svc, repo, _, _ = make()
        job(repo, 10)
        assert asyncio.run(svc.run()) == 2 and asyncio.run(svc.run()) == 0

    def test_the_limit_is_the_setting_and_the_hint_says_it(self):
        """@tc TC-API07-006-P05"""
        svc, repo, _, _ = make(days=3)
        old = job(repo, 4)
        assert asyncio.run(svc.run()) == 2
        assert "within 3 days" in asyncio.run(repo.rows(TENANT, old))[0].hint

    def test_the_setting_has_a_default_of_7_and_a_range_of_1_to_30(self):
        """@tc TC-API07-006-S03"""
        from config.security_settings import SecuritySettings
        assert SecuritySettings(environment="test").held_photo_days == 7
        for bad in (0, 31):
            with pytest.raises(ValueError):
                SecuritySettings(environment="test", held_photo_days=bad)

    def test_the_limit_must_be_at_least_a_day(self):
        """@tc TC-API07-006-S01"""
        with pytest.raises(ValueError):
            make(days=0)

    def test_the_audit_note_holds_counts_only(self):
        """@tc TC-API07-006-S02"""
        svc, repo, audit, _ = make()
        job(repo, 8)
        asyncio.run(svc.run())
        assert "sealed" not in str(audit.rows) and "Name" not in str(audit.rows) and "E1" not in str(audit.rows)
