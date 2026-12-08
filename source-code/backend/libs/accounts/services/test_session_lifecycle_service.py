"""
@file     libs/accounts/services/test_session_lifecycle_service.py
@module   Access control
@description
  Tests of SessionLifecycleService.
  In plain words: refresh swaps values once, idle ends with minutes, lock and offboarding refuse, sign-out ends on the server.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-02
@contract -
"""
import asyncio

import pytest

from libs.accounts.errors.idle_session_exception import IdleSessionException
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.session_lifecycle_service import SessionLifecycleService
from libs.accounts.services.session_service import SessionService
from libs.audit import InMemoryAuditWriter
from libs.common import FakeClock, ForbiddenException, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository
from tests.security.helpers.memory_session_repository import MemorySessionRepository


class Store:
    def __init__(self, values=None):
        self.values = values

    async def read(self):
        return self.values

    async def write(self, values):
        self.values = values


def run(c):
    return asyncio.run(c)


class Kit:
    def __init__(self, gate=None, settings=None):
        self.clock, self.audit = FakeClock(), InMemoryAuditWriter()
        self.users, self.repo = MemoryAdminUserRepository(), MemorySessionRepository()
        self.user = self.users.add("a@x.org", "h")
        self.sessions = SessionService(self.repo, SecureTokenService(), SessionTimePolicy(), self.clock)
        self.svc = SessionLifecycleService(self.sessions, self.users, AuthSettingsService(Store(settings), self.audit),
                                           AuthAuditService(self.audit), self.clock, gate)
        self.first = run(self.sessions.create(self.user.id))


class TestSessionLifecycleService:
    def test_refresh_gives_new_values_and_the_old_value_is_spent(self):
        """@tc TC-LGN01-004-P01"""
        k = Kit()
        second = run(k.svc.refresh(k.first["refresh"]))
        assert second["refresh"] != k.first["refresh"] and run(k.sessions.validate(second["access"])).user_id == k.user.id
        with pytest.raises(UnauthorizedException):
            run(k.svc.refresh(k.first["refresh"]))
        with pytest.raises(UnauthorizedException):  # a reused old value ended the whole session
            run(k.sessions.validate(second["access"]))

    def test_idle_session_is_refused_with_the_minutes(self):
        """@tc TC-LGN01-004-P01"""
        k = Kit()
        k.clock.advance(minutes=16)
        with pytest.raises(IdleSessionException) as e:
            run(k.svc.refresh(k.first["refresh"]))
        assert e.value.idle_minutes == 15 and e.value.http_status == 401
        assert k.audit.entries[-1]["details"] == {"event": "signed_out", "reason": "idle"}

    def test_the_idle_limit_comes_from_the_settings(self):
        """@tc TC-LGN01-004-P02"""
        k = Kit(settings={"idle_minutes": 30})
        k.clock.advance(minutes=20)
        assert run(k.svc.refresh(k.first["refresh"]))["access"]
        k.clock.advance(minutes=31)
        with pytest.raises(IdleSessionException) as e:
            run(k.svc.refresh(k.first["refresh"]))
        assert e.value.idle_minutes == 30

    def test_sign_out_ends_the_session_on_the_server(self):
        """@tc TC-LGN01-004-P01"""
        k = Kit()
        run(k.svc.sign_out(k.first["session_id"], k.user.id))
        with pytest.raises(UnauthorizedException):
            run(k.sessions.validate(k.first["access"]))
        with pytest.raises(UnauthorizedException):
            run(k.svc.refresh(k.first["refresh"]))
        assert k.audit.entries[-1]["details"]["reason"] == "user"

    def test_locked_meanwhile_is_401(self):
        """@tc TC-LGN01-004-P01"""
        k = Kit()
        k.user.status = "locked"
        with pytest.raises(UnauthorizedException):
            run(k.svc.refresh(k.first["refresh"]))

    def test_unknown_refresh_value_is_401(self):
        """@tc TC-LGN01-004-P01"""
        with pytest.raises(UnauthorizedException):
            run(Kit().svc.refresh("nothing"))

    def test_offboarded_tenant_is_refused_by_the_gate(self):
        """@tc TC-LGN01-004-S01"""
        async def gate(_tenant):
            raise ForbiddenException("tenant")
        k = Kit(gate=gate)
        k.user.tenant_id = __import__("uuid").uuid4()
        with pytest.raises(ForbiddenException):
            run(k.svc.refresh(k.first["refresh"]))
