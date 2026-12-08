"""
@file     apps/scheduler/tasks/test_audit_retention_task.py
@module   Audit and logging
@description
  Unit tests of the audit retention and integrity tasks and the verify command.
  In plain words: the nightly purge keeps recent rows, the nightly check raises the alert counter on a change.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/scheduler/tasks/test_audit_retention_task.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-07
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

from pydantic import SecretStr

from apps.control_panel.commands.verify_audit_chain_command import VerifyAuditChainCommand
from apps.scheduler.tasks.audit_integrity_task import AuditIntegrityTask
from apps.scheduler.tasks.audit_retention_task import AuditRetentionTask
from config.security_settings import SecuritySettings
from libs.audit import (
    AuditAction,
    AuditChainService,
    AuditRetentionService,
    AuditService,
    AuditVerifyService,
    InMemoryAuditWriter,
    MemoryAuditRepository,
    MemorySealStore,
)
from libs.common import FakeClock
from libs.observability import MetricsService

TENANT = uuid.UUID("cccccccc-0000-0000-0000-000000000005")
NOW = datetime(2026, 6, 10, 3, 0, tzinfo=UTC)
SETTINGS = SecuritySettings(audit_hmac_key=SecretStr("test-only-audit-key-five"))


def _count(metrics: MetricsService) -> float:
    lines = metrics.exposition().decode().splitlines()
    return float(next(x for x in lines if x.startswith("fdapi_audit_chain_broken_total")).split()[-1])


async def _write_yesterday(repo, chain):
    writer = AuditService(repo, chain, FakeClock(NOW - timedelta(hours=10)))
    for i in range(3):
        await writer.record("u1", AuditAction.SIGN_IN, f"s{i}", "success", TENANT, {})


class TestAuditRetentionTask:
    """
    @class TestAuditRetentionTask
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-07
    In plain words: the tests of the nightly tasks and the on-demand command.
    """

    def test_retention_purges_only_old_rows(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: rows older than the retention period go; recent rows stay; a checkpoint is written.
        """
        repo, chain, writer = MemoryAuditRepository(retention=True), AuditChainService(SETTINGS), InMemoryAuditWriter()
        clock = FakeClock(NOW)

        async def go():
            old = AuditService(repo, chain, FakeClock(NOW - timedelta(days=500)))
            new = AuditService(repo, chain, FakeClock(NOW - timedelta(days=5)))
            await old.record("u", AuditAction.SIGN_IN, "a", "success", TENANT, {})
            await new.record("u", AuditAction.SIGN_IN, "b", "success", TENANT, {})
            task = AuditRetentionTask(AuditRetentionService(repo, writer, clock, SETTINGS), clock, 12)
            return await task.run()

        assert asyncio.run(go()) == 1
        assert [r.target for r in repo.rows] == ["b"] and len(writer.entries) == 1

    def test_integrity_clean_then_tampered(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: a clean day is sealed and not counted; a changed entry raises the alert counter.
        """
        repo, chain, metrics = MemoryAuditRepository(), AuditChainService(SETTINGS), MetricsService()
        verify = AuditVerifyService(repo, chain, MemorySealStore())

        async def tenants():
            return [TENANT]

        task = AuditIntegrityTask(verify, metrics, FakeClock(NOW), tenants)
        asyncio.run(_write_yesterday(repo, chain))
        assert asyncio.run(task.run()) == [] and _count(metrics) == 0
        repo.rows[1].result = "failure"
        findings = asyncio.run(task.run())
        assert findings[0]["reason"] == "mac_mismatch" and _count(metrics) == 1

    def test_command_reports_break(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the on-demand command returns the first broken entry and raises the counter.
        """
        repo, chain, metrics = MemoryAuditRepository(), AuditChainService(SETTINGS), MetricsService()
        command = VerifyAuditChainCommand(AuditVerifyService(repo, chain, MemorySealStore()), metrics)
        asyncio.run(_write_yesterday(repo, chain))
        start, end = NOW - timedelta(days=1), NOW
        assert asyncio.run(command.run(TENANT, start, end)) is None
        repo.rows[0].actor = "intruder"
        assert asyncio.run(command.run(TENANT, start, end))["entry_id"] == 1 and _count(metrics) == 1
