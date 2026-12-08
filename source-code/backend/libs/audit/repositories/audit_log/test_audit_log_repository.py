"""
@file     libs/audit/repositories/audit_log/test_audit_log_repository.py
@module   Audit and logging
@description
  Tests of AuditLogModel and the audit repository.
  In plain words: rows have a MAC, the application cannot delete, and ranges are tenant-bound.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/repositories/audit_log/test_audit_log_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""
import asyncio
import uuid
from datetime import datetime, timedelta, timezone

import pytest

from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.repositories.audit_log import AuditLogDatabaseRepository, AuditLogRepository
from libs.audit.repositories.session_fakes import FakeAsyncSession

TENANT = uuid.UUID("33333333-3333-3333-3333-333333333333")
NOW = datetime(2026, 6, 1, 23, 0, tzinfo=timezone(timedelta(hours=5, minutes=30)))


class TestAuditLogRepository:
    """
    @class TestAuditLogRepository
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: the tests of this piece.
    """

    def test_model_has_a_row_mac_and_no_update_fields(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: each row has who, what, when, result and a MAC.
        """
        cols = set(AuditLogModel.__table__.columns.keys())
        assert {"actor", "action", "target", "result", "details", "created_at", "row_mac", "tenant_id"} <= cols
        assert AuditLogModel.__tablename__ == "audit_log"

    def test_contract_has_no_update_method_and_is_abstract(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the store offers append, range and delete_before only.
        """
        methods = {m for m in dir(AuditLogRepository) if not m.startswith("_")}
        assert methods == {"append", "range", "delete_before"}
        with pytest.raises(TypeError):
            AuditLogRepository()

    def test_append_adds_and_flushes(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: an entry is added and flushed in the caller's transaction.
        """
        session = FakeAsyncSession()
        row = AuditLogModel(action="sign_in", result="success", created_at=NOW, row_mac="0" * 64)
        assert asyncio.run(AuditLogDatabaseRepository(session).append(row)) is row
        assert session.added == [row] and session.flushed

    def test_range_is_tenant_bound_and_ordered(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: a range reads one tenant (or the platform rows) in time order, using bound values.
        """
        session = FakeAsyncSession(value=[])
        repo = AuditLogDatabaseRepository(session)
        assert asyncio.run(repo.range(TENANT, NOW, NOW + timedelta(days=1))) == []
        sql = session.last_sql()
        assert "audit_log.tenant_id =" in sql and "ORDER BY audit_log.created_at, audit_log.id" in sql
        asyncio.run(repo.range(None, NOW, NOW + timedelta(days=1)))
        assert "tenant_id IS NULL" in session.last_sql()

    def test_delete_is_refused_without_the_retention_role(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the normal repository cannot delete audit rows; the retention one can.
        """
        session = FakeAsyncSession(rowcount=3)
        with pytest.raises(PermissionError):
            asyncio.run(AuditLogDatabaseRepository(session).delete_before(NOW))
        assert session.statements == []
        assert asyncio.run(AuditLogDatabaseRepository(session, retention=True).delete_before(NOW)) == 3
        assert session.last_sql().startswith("DELETE FROM audit_log")
