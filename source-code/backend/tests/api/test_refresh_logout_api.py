"""
@file     tests/api/test_refresh_logout_api.py
@module   Session and credentials
@description
  Test pack of refresh, idle end and sign-out.
  In plain words: cases that run now use the real SessionService with the memory store; the route cases wait for the routes.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_refresh_logout_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-04
@contract C-LGN01-04, C-LGN01-05
"""
import asyncio
import uuid

import pytest

from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.session_service import SessionService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException
from tests.api.auth_app_kit import AuthAppKit
from tests.security.helpers.memory_session_repository import MemorySessionRepository

USER = uuid.UUID("44444444-4444-4444-4444-444444444444")


def _kit():
    clock = FakeClock()
    return SessionService(MemorySessionRepository(), SecureTokenService(), SessionTimePolicy(), clock), clock


def run(coro):
    return asyncio.run(coro)


class TestRefreshLogoutApi:
    """
    @class TestRefreshLogoutApi
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-04
    In plain words: refresh, idle end and sign-out as the session service behaves; the route cases run against the real routes.
    """

    def test_refresh_replaces_value(self):
        """@tc TC-LGN01-004-P01"""
        svc, _ = _kit()
        first = run(svc.create(USER))
        second = run(svc.rotate(first["refresh"]))
        assert second["refresh"] != first["refresh"] and second["access"] != first["access"]
        assert run(svc.validate(second["access"])).user_id == USER

    def test_old_refresh_value_ends_session(self):
        """@tc TC-LGN01-004-S01"""
        svc, _ = _kit()
        first = run(svc.create(USER))
        second = run(svc.rotate(first["refresh"]))
        with pytest.raises(UnauthorizedException):
            run(svc.rotate(first["refresh"]))
        with pytest.raises(UnauthorizedException):
            run(svc.validate(second["access"]))

    def test_idle_session_is_refused(self):
        """@tc TC-LGN01-004-P01"""
        svc, clock = _kit()
        made = run(svc.create(USER))
        clock.advance(minutes=16)
        with pytest.raises(UnauthorizedException):
            run(svc.validate(made["access"]))

    def test_logout_ends_server_side(self):
        """@tc TC-LGN01-004-P01"""
        svc, _ = _kit()
        made = run(svc.create(USER))
        run(svc.revoke(made["session_id"]))
        with pytest.raises(UnauthorizedException):
            run(svc.rotate(made["refresh"]))

    def test_call_after_logout_refused(self):
        """@tc TC-LGN01-004-P01"""
        svc, _ = _kit()
        made = run(svc.create(USER))
        run(svc.revoke(made["session_id"]))
        with pytest.raises(UnauthorizedException):
            run(svc.validate(made["access"]))

    def test_route_idle_401_with_minutes(self):
        """@tc TC-LGN01-004-P01"""
        k = AuthAppKit()
        k.login()
        k.submit()
        k.clock.advance(minutes=16)
        r = k.client.post("/admin/v1/auth/refresh")
        assert r.status_code == 401 and r.json()["idle_minutes"] == 15

    def test_route_locked_meanwhile_401(self):
        """@tc TC-LGN01-004-P01"""
        k = AuthAppKit()
        k.login()
        k.submit()
        k.user.status = "locked"
        assert k.client.post("/admin/v1/auth/refresh").status_code == 401
