"""
@file     libs/accounts/services/test_auth_audit_service.py
@module   Audit
@description
  Tests of AuthAuditService.
  In plain words: each event writes one row with the event name, no secret, and a failure is counted.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-01
@contract -
"""
import asyncio
import uuid

import pytest

from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.audit import AuditAction, InMemoryAuditWriter

U, T, X = (uuid.UUID(f"{n}" * 8 + "-0000-0000-0000-" + f"{n}" * 12) for n in "123")


class Metrics:
    def __init__(self):
        self.seen = []

    def count_failed_sign_in(self, scope):
        self.seen.append(scope)


def _kit():
    w, m = InMemoryAuditWriter(), Metrics()
    return AuthAuditService(w, m), w, m


def run(c):
    return asyncio.run(c)


class TestAuthAuditService:
    def test_good_sign_in_is_one_row_and_not_counted(self):
        """@tc TC-LGN01-006-P01"""
        svc, w, m = _kit()
        run(svc.record_sign_in(U, T, True))
        assert len(w.entries) == 1 and w.entries[0]["action"] == AuditAction.SIGN_IN and w.entries[0]["details"]["event"] == "sign_in_ok" and m.seen == []

    def test_failed_sign_in_is_a_refusal_and_counted_by_scope(self):
        """@tc TC-LGN01-006-P02"""
        svc, w, m = _kit()
        run(svc.record_sign_in(None, None, False, reason="unknown_user", role_scope="tenant_admin"))
        assert w.entries[0]["action"] == AuditAction.REFUSAL and w.entries[0]["actor"] is None and m.seen == ["tenant_admin"]

    def test_lock_unlock_reset_approval_password_registration(self):
        """@tc TC-LGN01-006-P01"""
        svc, w, _ = _kit()
        run(svc.record_lock(U, T)); run(svc.record_unlock(X, U, T)); run(svc.record_reset_request(U, T))
        run(svc.record_approval(X, U, T)); run(svc.record_password_set(U, T)); run(svc.record_registration(U, T))
        assert [e["details"]["event"] for e in w.entries] == ["locked", "unlocked", "reset_requested", "reset_approved", "password_set", "factor_registered"]
        assert w.entries[1]["target"] == str(U) and w.entries[1]["actor"] == str(X)

    def test_no_secret_reaches_the_row(self):
        """@tc TC-LGN01-006-S01"""
        svc, w, _ = _kit()
        run(svc._write(__import__("libs.accounts.enums.auth_event_enum", fromlist=["AuthEvent"]).AuthEvent.SIGN_IN_OK, AuditAction.SIGN_IN, U, T, "ok",
                       {"password": "p", "code": "123456", "ok": 1}))
        assert w.entries[0]["details"] == {"event": "sign_in_ok", "ok": 1}

    def test_a_store_failure_is_raised_not_swallowed(self):
        """@tc TC-LGN01-006-S01"""
        svc = AuthAuditService(InMemoryAuditWriter(fail=True))
        with pytest.raises(ConnectionError):
            run(svc.record_sign_in(U, T, True))

    def test_a_refused_approval_is_a_refusal_row_naming_the_target(self):
        """@tc TC-LGN01-011-S03"""
        svc, w, _ = _kit()
        run(svc.record_approval_refused(X, U, T))
        assert w.entries[0]["action"] == AuditAction.REFUSAL and w.entries[0]["details"]["event"] == "reset_refused" and w.entries[0]["target"] == str(U)
