"""
@file     libs/access/services/test_access_guard_service.py
@module   Access control
@description
  AccessGuardService: authenticate, ask the role policy, refuse and record; a failing check is a refusal.
  In plain words: a good caller gets a principal; a wrong caller is refused and logged; a broken check is a 503.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/test_access_guard_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-05
@contract C-SEC01-01
"""

import asyncio
import json

import pytest

from libs.access.policies.role_permission_policy import RolePermissionPolicy
from libs.access.services.access_guard_service import AccessGuardService
from libs.access.services.refusal_recorder_service import RefusalRecorderService
from libs.audit import AuditAction, InMemoryAuditWriter
from libs.common import (
    KIND_KEY,
    KIND_USER,
    ForbiddenException,
    PermissionCode,
    Principal,
    RoleCode,
    ServiceUnavailableException,
    UnauthorizedException,
)
from libs.observability import LogSinkPort, MetricsService, SecurityLogService

TENANT, OTHER = "11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222"
SECRET_TEXT = "inner-detail-do-not-leak"


class ListSink(LogSinkPort):
    def __init__(self):
        self.lines = []

    def write(self, line):
        self.lines.append(line)


class Auth:
    """Authentication stand-in: returns the principal, or raises what it was given."""

    def __init__(self, result):
        self.result = result

    async def authenticate(self, _value):
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


def _build(key=None, session=None, audit=None):
    sink, audit, metrics = ListSink(), audit or InMemoryAuditWriter(), MetricsService()
    recorder = RefusalRecorderService(SecurityLogService(sink), audit, metrics)
    guard = AccessGuardService(Auth(key), Auth(session), RolePermissionPolicy(), recorder)
    return guard, sink, audit, metrics


def _key(scopes=("sites.read",)):
    return Principal(KIND_KEY, "keyid1", TENANT, scopes=frozenset(scopes))


def _user(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(KIND_USER, "u-1", tenant, role)


def _run(coro):
    return asyncio.run(coro)


class TestAccessGuardService:
    """
    @class TestAccessGuardService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-05
    In plain words: the one place that decides who may pass; a check that cannot decide refuses.
    """

    def test_good_key_with_scope_passes(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a key that holds the scope gets its principal back and nothing is logged as refused.
        """
        guard, sink, audit, _ = _build(key=_key())
        assert _run(guard.authorize_key("raw", PermissionCode.SITES_READ)).tenant_id == TENANT
        assert sink.lines == [] and audit.entries == []

    def test_key_without_scope_is_forbidden_and_recorded(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a key without the scope gets 403, and the refusal is logged, audited and counted.
        """
        guard, sink, audit, metrics = _build(key=_key(scopes=()))
        with pytest.raises(ForbiddenException):
            _run(guard.authorize_key("raw", PermissionCode.SITES_READ, {"route": "/v1/sites"}))
        assert json.loads(sink.lines[0])["event"] == "refusal"
        assert audit.entries[0]["action"] == AuditAction.REFUSAL and audit.entries[0]["result"] == "refused"
        assert b'fdapi_refusal_total{route="/v1/sites"} 1.0' in metrics.exposition()

    def test_wrong_key_keeps_the_401_error(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a wrong key is a 401 refusal, not a 503; it is logged with its reason code only.
        """
        guard, sink, _, _ = _build(key=UnauthorizedException("key refused"))
        with pytest.raises(UnauthorizedException):
            _run(guard.authorize_key("raw", PermissionCode.SITES_READ, {"route": "/v1/sites"}))
        assert json.loads(sink.lines[0])["reason"] == "key refused"

    def test_session_role_is_checked_on_every_call(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a Viewer is refused a manage permission; a Tenant Administrator passes on the own tenant.
        """
        guard, _, _, _ = _build(session=_user(RoleCode.VIEWER))
        with pytest.raises(ForbiddenException):
            _run(guard.authorize_session("tok", PermissionCode.USERS_MANAGE, TENANT))
        guard, _, _, _ = _build(session=_user())
        assert _run(guard.authorize_session("tok", PermissionCode.USERS_MANAGE, TENANT)).role == RoleCode.TENANT_ADMIN

    def test_session_of_another_tenant_is_forbidden(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a tenant user asking for another tenant's route is refused.
        """
        guard, _, audit, _ = _build(session=_user())
        with pytest.raises(ForbiddenException):
            _run(guard.authorize_session("tok", PermissionCode.USERS_MANAGE, OTHER))
        assert len(audit.entries) == 1

    @pytest.mark.security
    @pytest.mark.parametrize("entry", ["authorize_key", "authorize_session"])
    def test_tc_sec01_001_s02_unexpected_error_is_503_and_no_principal(self, entry):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: when the check itself blows up, the answer is the 503 refusal, with no inner text.
        """
        guard, sink, _, _ = _build(key=RuntimeError(SECRET_TEXT), session=RuntimeError(SECRET_TEXT))
        args = ("raw", PermissionCode.SITES_READ) if entry == "authorize_key" else ("tok", PermissionCode.SITES_READ, TENANT)
        with pytest.raises(ServiceUnavailableException) as caught:
            _run(getattr(guard, entry)(*args))
        assert SECRET_TEXT not in str(caught.value) and caught.value.message != SECRET_TEXT
        assert SECRET_TEXT not in "".join(sink.lines)

    @pytest.mark.security
    def test_tc_sec01_001_s02_failing_audit_still_refuses(self):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a refusal whose audit write fails is still a refusal, and the log line is still written.
        """
        guard, sink, _, _ = _build(key=_key(scopes=()), audit=InMemoryAuditWriter(fail=True))
        with pytest.raises(ForbiddenException):
            _run(guard.authorize_key("raw", PermissionCode.SITES_READ, {"route": "/v1/sites"}))
        assert len(sink.lines) == 1

    @pytest.mark.security
    def test_tc_sec01_001_s01_refuse_never_raises(self):
        """
        @tc TC-SEC01-001-S01
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: even with log, audit and counter all failing, `refuse` returns and does not allow anything.
        """
        class Broken:
            def __getattr__(self, _name):
                def fail(*_a, **_k):
                    raise RuntimeError(SECRET_TEXT)
                return fail

        guard = AccessGuardService(Auth(None), Auth(None), RolePermissionPolicy(), Broken())
        assert _run(guard.refuse("test_reason", {"route": "/v1/sites"})) is None
