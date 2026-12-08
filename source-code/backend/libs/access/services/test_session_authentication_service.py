"""
@file     libs/access/services/test_session_authentication_service.py
@module   Access control
@description
  SessionAuthenticationService: session cookie value to Principal, role read from the database every request.
  In plain words: a live session gives its user with the role held now; an ended session or a locked user is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/test_session_authentication_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-04
"""

import asyncio
import uuid
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest

from libs.access.services.session_authentication_service import SessionAuthenticationService
from libs.accounts import SessionRepository, SessionService, SessionTimePolicy
from libs.common import FakeClock, RoleCode, SecureTokenService, UnauthorizedException

USER_ID = uuid.UUID("00000000-0000-4000-8000-0000000000a1")
TENANT = "11111111-1111-4111-8111-111111111111"


class MemorySessions(SessionRepository):
    def __init__(self):
        self.rows = {}

    async def get_by_access_hash(self, access_hash):
        return next((r for r in self.rows.values() if r.access_hash == access_hash), None)

    async def get_by_refresh_hash(self, refresh_hash):
        return None

    async def insert(self, session):
        self.rows[session.id] = session
        return session

    async def rotate(self, session_id, access_hash, refresh_hash, access_expires_at):
        return True

    async def revoke(self, session_id, now):
        self.rows[session_id].revoked_at = now

    async def touch(self, session_id, now, idle_expires_at):
        self.rows[session_id].last_seen_at = now


class MemoryUsers:
    """Stand-in for UserRepository.get: one account that a test can change between two requests."""

    def __init__(self):
        self.user = SimpleNamespace(id=USER_ID, tenant_id=uuid.UUID(TENANT), role_code="20001",
                                    status="active", locked_at=None)
        self.reads = 0

    async def get(self, user_id):
        self.reads += 1
        return self.user if user_id == USER_ID else None


def _build():
    clock, repo, users = FakeClock(), MemorySessions(), MemoryUsers()
    sessions = SessionService(repo, SecureTokenService(), SessionTimePolicy(), clock)
    return SessionAuthenticationService(sessions, users), sessions, users, clock


def _login(sessions):
    return asyncio.run(sessions.create(USER_ID))["access"]


def _auth(service, token):
    return asyncio.run(service.authenticate(token))


class TestSessionAuthenticationService:
    """
    @class TestSessionAuthenticationService
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-04
    In plain words: a session cookie is a user only while the session and the account are in good standing.
    """

    def test_live_session_gives_user_principal(self):
        """
        @tc -
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: a live session returns a user principal with the role and tenant of the account.
        """
        service, sessions, _, _ = _build()
        principal = _auth(service, _login(sessions))
        assert principal.is_user() and principal.role == RoleCode.TENANT_ADMIN
        assert principal.subject_id == str(USER_ID) and principal.tenant_id == TENANT

    @pytest.mark.security
    def test_tc_sec01_001_s02(self):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: the role is read from the account on every request, so a role change applies at once.
        """
        service, sessions, users, _ = _build()
        token = _login(sessions)
        assert _auth(service, token).role == RoleCode.TENANT_ADMIN
        users.user.role_code = str(int(RoleCode.VIEWER))
        assert _auth(service, token).role == RoleCode.VIEWER
        assert users.reads == 2

    @pytest.mark.security
    @pytest.mark.parametrize("change", ["locked", "disabled", "unknown_role", "deleted"])
    def test_locked_or_unusable_account_is_refused(self, change):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: a locked, disabled or removed account, or a role nobody knows, is refused with the 401 error.
        """
        service, sessions, users, _ = _build()
        token = _login(sessions)
        if change == "locked":
            users.user.locked_at = datetime(2026, 1, 1, tzinfo=UTC)
        elif change == "disabled":
            users.user.status = "disabled"
        elif change == "unknown_role":
            users.user.role_code = "99999"
        else:
            users.user = None
        with pytest.raises(UnauthorizedException):
            _auth(service, token)

    @pytest.mark.security
    @pytest.mark.parametrize("token", [None, "", "not-a-session-value"])
    def test_unknown_session_value_is_refused(self, token):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: a missing or unknown cookie value is refused.
        """
        service, _, _, _ = _build()
        with pytest.raises(UnauthorizedException):
            _auth(service, token)

    @pytest.mark.security
    def test_idle_expired_or_signed_out_session_is_refused(self):
        """
        @tc TC-SEC01-001-S02
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: after 16 minutes of idle time, and after sign-out, the same cookie is refused.
        """
        service, sessions, _, clock = _build()
        old = _login(sessions)
        clock.advance(minutes=16)
        with pytest.raises(UnauthorizedException):
            _auth(service, old)
        fresh = asyncio.run(sessions.create(USER_ID))
        asyncio.run(sessions.revoke(fresh["session_id"]))
        with pytest.raises(UnauthorizedException):
            _auth(service, fresh["access"])


class TestClosedTenant:
    """@tc TC-LGN01-004-S01  In plain words: a person of a suspended or offboarded tenant is refused on every request; a platform person is not asked."""

    @staticmethod
    def _with_check(answer):
        service, sessions, users, clock = _build()
        asked = []

        async def open_(tenant_id):
            asked.append(tenant_id)
            return answer

        return SessionAuthenticationService(sessions, users, open_), sessions, users, asked

    def test_closed_tenant_is_refused(self):
        service, sessions, _, asked = self._with_check(False)
        token = _login(sessions)
        with pytest.raises(UnauthorizedException):
            _auth(service, token)
        assert asked == [TENANT]

    def test_open_tenant_is_allowed(self):
        service, sessions, _, _ = self._with_check(True)
        assert _auth(service, _login(sessions)).tenant_id == TENANT

    def test_platform_person_is_not_checked(self):
        service, sessions, users, asked = self._with_check(False)
        users.user.tenant_id = None
        assert _auth(service, _login(sessions)).tenant_id is None
        assert asked == []
