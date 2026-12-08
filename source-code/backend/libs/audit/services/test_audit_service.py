"""
@file     libs/audit/services/test_audit_service.py
@module   Audit and logging
@description
  Unit tests of AuditService: masks details, sets the row MAC, appends; a failure is raised.
  In plain words: the audit service writes one signed, masked entry per event and never hides a failure.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/test_audit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018, US-SEC01-004
@subtask  ST-SEC01-018-BE-03
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit.enums.audit_action_enum import AuditAction
from libs.audit.services.audit_chain_service import AuditChainService
from libs.audit.services.audit_service import AuditService
from libs.audit.services.audit_store_fakes import MemoryAuditRepository
from libs.common import FakeClock

TENANT = uuid.UUID("cccccccc-0000-0000-0000-000000000004")
NOW = datetime(2026, 3, 1, 12, 0, tzinfo=UTC)
CHAIN = AuditChainService(SecuritySettings(audit_hmac_key=SecretStr("test-only-audit-key-four")))


def _build(repo=None):
    repo = repo or MemoryAuditRepository()
    return AuditService(repo, CHAIN, FakeClock(NOW)), repo


class _FailingRepo(MemoryAuditRepository):
    async def append(self, entry):
        raise ConnectionError("store down")


class TestAuditService:
    """
    @class TestAuditService
    @story US-SEC01-018, US-SEC01-004
    @subtask ST-SEC01-018-BE-03
    In plain words: the tests of the audit service.
    """

    def test_tc_sec01_018_s02(self):
        """
        @tc TC-SEC01-018-S02
        @story US-SEC01-018
        @ac AC-SEC01-018-02
        In plain words: an entry has who, what, when (UTC), result, a valid row MAC and no secret details.
        """
        service, repo = _build()
        asyncio.run(service.record("u1", AuditAction.SIGN_IN, "session", "failure", TENANT,
                                   {"ip": "10.0.0.1", "password": "x-secret-2"}))
        row = repo.rows[0]
        assert (row.actor, row.action, row.result, row.created_at) == ("u1", "sign_in", "failure", NOW)
        assert CHAIN.matches(row) and "x-secret-2" not in str(row.details)

    def test_tc_sec01_004_s01(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004
        In plain words: a role change is written with the actor, the target user and the result.
        """
        service, repo = _build()
        asyncio.run(service.record("admin-1", AuditAction.ROLE_CHANGE, "user-9", "success", TENANT, {"to": "viewer"}))
        row = repo.rows[0]
        assert (row.action, row.target, row.details) == ("role_change", "user-9", {"to": "viewer"})

    def test_store_failure_is_raised(self):
        """
        @story US-SEC01-018
        In plain words: when the store fails the caller sees the error; nothing is swallowed.
        """
        service, _ = _build(_FailingRepo())
        with pytest.raises(ConnectionError):
            asyncio.run(service.record("u1", AuditAction.REFUSAL, "/v1/x", "refused", TENANT, None))

    def test_caller_details_not_changed(self):
        """
        @story US-SEC01-018
        In plain words: the caller's own dictionary keeps its values; only the stored copy is masked.
        """
        service, _ = _build()
        details = {"token": "x-secret-3"}
        asyncio.run(service.record("u1", AuditAction.ADMIN_ACTION, None, "success", None, details))
        assert details == {"token": "x-secret-3"}
