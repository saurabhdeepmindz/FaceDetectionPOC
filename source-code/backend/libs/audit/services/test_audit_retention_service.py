"""
@file     libs/audit/services/test_audit_retention_service.py
@module   Audit and logging
@description
  Unit tests of AuditRetentionService and the InMemoryAuditWriter stand-in.
  In plain words: a purge writes its checkpoint first, deletes only old rows, and only with the retention role.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/test_audit_retention_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-06
"""
import asyncio
from datetime import UTC, datetime, timedelta

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit.enums.audit_action_enum import AuditAction
from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.services.audit_fakes import InMemoryAuditWriter
from libs.audit.services.audit_retention_service import AuditRetentionService
from libs.audit.services.audit_store_fakes import MemoryAuditRepository
from libs.common import FakeClock

NOW = datetime(2027, 6, 1, 12, 0, tzinfo=UTC)


def _run(coro):
    return asyncio.run(coro)


def _build(retention=True, writer=None):
    repo = MemoryAuditRepository(retention=retention)
    for age_days in (500, 400, 100, 5):
        _run(repo.append(AuditLogModel(tenant_id=None, actor="a", action="sign_in", target=None, result="ok",
                                       details={}, created_at=NOW - timedelta(days=age_days), row_mac="m")))
    writer = writer or InMemoryAuditWriter()
    settings = SecuritySettings(audit_retention_months=12, audit_hmac_key=SecretStr("test-only-k"))
    return AuditRetentionService(repo, writer, FakeClock(NOW), settings), repo, writer


class TestAuditRetentionService:
    """
    @class TestAuditRetentionService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-06
    In plain words: the tests of this piece.
    """

    def test_purge_writes_checkpoint_then_deletes_old_rows(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: rows older than the cut-off go; younger stay; the checkpoint names the cut-off.
        """
        svc, repo, writer = _build()
        removed = _run(svc.purge_before(NOW - timedelta(days=380)))
        assert removed == 2 and len(repo.rows) == 2
        entry = writer.entries[0]
        assert entry["action"] == AuditAction.ADMIN_ACTION and entry["target"] == "audit_retention"
        assert entry["details"]["cutoff"] == (NOW - timedelta(days=380)).isoformat()

    def test_checkpoint_failure_stops_the_purge(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: if the checkpoint cannot be written nothing is deleted.
        """
        svc, repo, _ = _build(writer=InMemoryAuditWriter(fail=True))
        with pytest.raises(ConnectionError):
            _run(svc.purge_before(NOW - timedelta(days=380)))
        assert len(repo.rows) == 4

    def test_cutoff_inside_retention_period_is_refused(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: nothing younger than 12 months can be purged; neither can a future or zone-less cut-off.
        """
        svc, repo, writer = _build()
        for bad in (NOW - timedelta(days=100), NOW + timedelta(days=1), datetime(2025, 1, 1)):
            with pytest.raises(ValueError):
                _run(svc.purge_before(bad))
        assert len(repo.rows) == 4 and writer.entries == []

    def test_application_role_cannot_delete(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: a repository without the retention role refuses the delete.
        """
        svc, repo, _ = _build(retention=False)
        with pytest.raises(PermissionError):
            _run(svc.purge_before(NOW - timedelta(days=380)))
        assert len(repo.rows) == 4

    def test_in_memory_writer_records_and_can_fail(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the stand-in keeps what it is given and raises when told to fail.
        """
        writer = InMemoryAuditWriter()
        _run(writer.record("u", AuditAction.LOCK, "u2", "success", None, {"k": 1}))
        assert writer.entries[0]["details"] == {"k": 1}
        writer.fail = True
        with pytest.raises(ConnectionError):
            _run(writer.record("u", AuditAction.LOCK, None, "success"))
