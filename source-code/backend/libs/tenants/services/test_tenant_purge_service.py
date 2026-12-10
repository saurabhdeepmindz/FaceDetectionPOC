"""
@file     libs/tenants/services/test_tenant_purge_service.py
@module   Tenant lifecycle
@description  Tests of the keep-period purge: only an offboarded tenant past its keep date, once, one failure does not stop the others, audit note with a count only.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-015
@subtask  ST-PLT01-015-BE-04
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

from libs.common import FakeClock
from libs.tenants import TenantPurgeService
from libs.tenants.repositories.tenant_purge.fakes import MemoryTenantPurgeRepository

NOW = datetime(2026, 12, 10, 12, tzinfo=UTC)


class Audit:
    def __init__(self, fail=False):
        self.rows, self.fail = [], fail

    async def record(self, **kw):
        if self.fail:
            raise RuntimeError("audit down")
        self.rows.append(kw)


def world():
    repo = MemoryTenantPurgeRepository()
    ids = {name: uuid.uuid4() for name in ("due", "early", "active", "suspended", "done", "nodate")}
    repo.tenants[ids["due"]] = {"status": "offboarded", "keep_until": NOW - timedelta(days=1), "purged": False, "rows": 40}
    repo.tenants[ids["early"]] = {"status": "offboarded", "keep_until": NOW + timedelta(days=1), "purged": False, "rows": 5}
    repo.tenants[ids["active"]] = {"status": "active", "keep_until": None, "purged": False, "rows": 9}
    repo.tenants[ids["suspended"]] = {"status": "suspended", "keep_until": NOW - timedelta(days=400), "purged": False, "rows": 9}
    repo.tenants[ids["done"]] = {"status": "offboarded", "keep_until": NOW - timedelta(days=30), "purged": True, "rows": 0}
    repo.tenants[ids["nodate"]] = {"status": "offboarded", "keep_until": None, "purged": False, "rows": 3}
    return repo, ids


class TestTenantPurge:
    def test_only_an_offboarded_tenant_past_its_keep_date_is_purged(self):
        """@tc TC-PLT01-015-P01"""
        repo, ids = world()
        audit = Audit()
        assert asyncio.run(TenantPurgeService(repo, audit, FakeClock(NOW)).run()) == 1
        assert repo.tenants[ids["due"]]["purged"] and repo.tenants[ids["due"]]["rows"] == 0
        for name in ("early", "active", "suspended", "nodate"):
            assert not repo.tenants[ids[name]]["purged"] and repo.tenants[ids[name]]["rows"] > 0
        assert audit.rows[0]["details"] == {"event": "tenant_data_purged", "rows": 40} and audit.rows[0]["tenant_id"] == ids["due"]

    def test_a_second_pass_finds_nothing(self):
        """@tc TC-PLT01-015-P02"""
        repo, _ = world()
        svc = TenantPurgeService(repo, Audit(), FakeClock(NOW))
        assert asyncio.run(svc.run()) == 1 and asyncio.run(svc.run()) == 0

    def test_the_keep_date_arriving_makes_a_tenant_due(self):
        """@tc TC-PLT01-015-P03"""
        repo, ids = world()
        clock = FakeClock(NOW)
        svc = TenantPurgeService(repo, Audit(), clock)
        asyncio.run(svc.run())
        clock.advance(days=2)
        assert asyncio.run(svc.run()) == 1 and repo.tenants[ids["early"]]["purged"]

    def test_one_failing_tenant_does_not_stop_the_others(self):
        """@tc TC-PLT01-015-S01"""
        repo, ids = world()
        second = uuid.uuid4()
        repo.tenants[second] = {"status": "offboarded", "keep_until": NOW - timedelta(days=2), "purged": False, "rows": 7}
        real = repo.purge

        async def flaky(tenant_id):
            if tenant_id == ids["due"]:
                raise RuntimeError("boom")
            return await real(tenant_id)

        repo.purge = flaky
        assert asyncio.run(TenantPurgeService(repo, Audit(), FakeClock(NOW)).run()) == 1
        assert repo.tenants[second]["purged"] and not repo.tenants[ids["due"]]["purged"]

    def test_the_repository_refuses_a_tenant_that_is_not_due(self):
        """@tc TC-PLT01-015-S02"""
        repo, ids = world()
        asyncio.run(repo.due(NOW))
        for name in ("early", "active", "suspended", "done", "nodate"):
            try:
                asyncio.run(repo.purge(ids[name]))
            except ValueError:
                continue
            raise AssertionError(name)

    def test_a_failing_audit_note_does_not_undo_or_stop_the_purge(self):
        """@tc TC-PLT01-015-S03"""
        repo, ids = world()
        assert asyncio.run(TenantPurgeService(repo, Audit(fail=True), FakeClock(NOW)).run()) == 1
        assert repo.tenants[ids["due"]]["purged"]

    def test_the_audit_note_holds_the_tenant_and_a_count_only(self):
        """@tc TC-PLT01-015-S04"""
        repo, _ = world()
        audit = Audit()
        asyncio.run(TenantPurgeService(repo, audit, FakeClock(NOW)).run())
        assert set(audit.rows[0]["details"]) == {"event", "rows"}

    def test_the_setting_is_off_by_default(self):
        """@tc TC-PLT01-015-S05"""
        from config.security_settings import SecuritySettings
        assert SecuritySettings(environment="test").tenant_purge_enabled is False
