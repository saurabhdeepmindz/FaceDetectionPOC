"""
@file     tests/security/test_audit_events.py
@module   Audit and logging
@description
  Security tests: an audit entry with who, what, when and result is written for each kind of event, and the
  log shows a change or removal afterwards.
  In plain words: the real audit writer writes one entry per event, with a row MAC, and hides secret details.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_audit_events.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-09
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit import (
    AuditAction,
    AuditChainService,
    AuditVerifyService,
    MemoryAuditRepository,
    MemorySealStore,
)
from libs.audit.services import audit_service as audit_service_module
from libs.common import FakeClock

TENANT = uuid.UUID("cccccccc-0000-0000-0000-000000000003")
START = datetime(2026, 1, 1, tzinfo=UTC)
SETTINGS = SecuritySettings(audit_hmac_key=SecretStr("test-only-audit-key-three"))
EVENTS = [
    ("user-1", AuditAction.SIGN_IN, "session", "success"),
    ("user-1", AuditAction.SIGN_IN, "session", "failure"),
    ("key-7", AuditAction.REFUSAL, "/v1/faces", "refused"),
    ("admin-2", AuditAction.ADMIN_ACTION, "tenant-5", "success"),
    ("admin-2", AuditAction.ROLE_CHANGE, "user-9", "success"),
]


def _run(coro):
    return asyncio.run(coro)


def _real_audit_service():
    """Builds the real AuditService (card ST-SEC01-018-BE-03). Until that card is built the test is pending."""
    if "@status   built" not in (audit_service_module.__doc__ or ""):
        pytest.xfail("AuditService (ST-SEC01-018-BE-03) is not built yet; this test must pass once it is")
    repo, clock = MemoryAuditRepository(), FakeClock(START + timedelta(hours=10))
    chain = AuditChainService(SETTINGS)
    return audit_service_module.AuditService(repo, chain, clock), repo, chain


class TestAuditEvents:
    """
    @class TestAuditEvents
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-09
    In plain words: write events through the real audit service, then read the audit table.
    """

    def test_entry_per_event_type(self):
        """
        @tc TC-SEC01-018-S02
        @story US-SEC01-018
        @ac AC-SEC01-018-02
        In plain words: a sign-in (good or bad), a refusal, an administrator action and a role change each leave one entry
        with who, what, when, result and a valid MAC; a password in the details is not stored.
        """
        service, repo, chain = _real_audit_service()
        for actor, action, target, result in EVENTS:
            _run(service.record(actor, action, target, result, TENANT, {"ip": "10.0.0.1", "password": "x-secret-1"}))
        assert len(repo.rows) == len(EVENTS)
        for row, (actor, action, target, result) in zip(repo.rows, EVENTS, strict=True):
            assert (row.actor, row.action, row.target, row.result) == (actor, action.value, target, result)
            assert row.created_at.tzinfo is not None and chain.matches(row)
            assert "x-secret-1" not in str(row.details) and row.details["ip"] == "10.0.0.1"

    def test_changed_or_removed_entry_detected(self):
        """
        @tc TC-SEC01-018-S01
        @story US-SEC01-018
        @ac AC-SEC01-018-01
        In plain words: entries written by the real audit service, once sealed, show a later change or removal.
        """
        service, repo, chain = _real_audit_service()
        for actor, action, target, result in EVENTS:
            _run(service.record(actor, action, target, result, TENANT, {}))
        verify = AuditVerifyService(repo, chain, MemorySealStore())
        _run(verify.seal_day(TENANT, START.date()))
        end = START + timedelta(days=1)
        assert _run(verify.verify_chain(TENANT, START, end)) is None
        repo.rows[1].result = "success"
        assert _run(verify.verify_chain(TENANT, START, end))["reason"] == "mac_mismatch"
        repo.rows[1].result = "failure"
        repo.rows.pop(3)
        assert _run(verify.verify_chain(TENANT, START, end))["reason"] == "missing"
