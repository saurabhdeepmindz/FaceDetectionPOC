"""
@file     tests/api/test_code_step_api.py
@module   Access control
@description
  Test pack of step 2: the code is checked and the session is issued.
  In plain words: cases that run now use the real parts (token, used-code memory, return path, session issue, cookies); the route cases are skipped until auth_router exists (S58).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_code_step_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-16
@contract C-LGN01-02
"""
import asyncio
import uuid

import pytest
from fastapi import Response
from pydantic import ValidationError

from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.schemas.auth.code_request_schema import CodeRequestSchema
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from config.console_routes import ConsoleRoutes
from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.invalid_code_exception import InvalidCodeException
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.accepted_code_service import AcceptedCodeService
from libs.accounts.services.session_cookie_service import SessionCookieService
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.session_service import SessionService
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.cache import InMemoryCacheStore
from libs.common import FakeClock, SecureTokenService, UnauthorizedException
from tests.api.auth_app_kit import AuthAppKit
from tests.security.helpers.memory_session_repository import MemorySessionRepository

USER = uuid.UUID("33333333-3333-3333-3333-333333333333")


def _sessions():
    return SessionService(MemorySessionRepository(), SecureTokenService(), SessionTimePolicy(), FakeClock())


class TestCodeStepApi:
    """
    @class TestCodeStepApi
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-16
    In plain words: the cases of step 2, split into what runs now and what waits for the route.
    """

    def test_right_code_issues_session(self):
        """@tc TC-LGN01-002-P01"""
        sessions = _sessions()
        made = asyncio.run(SessionIssueService(sessions).issue_session(USER))
        assert asyncio.run(sessions.validate(made["access"])).user_id == USER

    def test_wrong_code_own_message(self):
        """@tc TC-LGN01-002-P02"""
        e = InvalidCodeException()
        assert e.http_status == 401 and e.code != "INVALID_CREDENTIALS"

    def test_no_step_one_401(self):
        """@tc TC-LGN01-002-J02"""
        assert StepOneTokenService(InMemoryCacheStore()).consume("never-issued") is None
        assert StepOneTokenService(InMemoryCacheStore()).consume(None) is None

    def test_used_code_refused(self):
        """@tc TC-LGN01-002-S01"""
        codes = AcceptedCodeService(InMemoryCacheStore())
        assert codes.claim(str(USER), "123456") is True and codes.claim(str(USER), "123456") is False

    def test_new_session_replaces_old(self):
        """@tc TC-LGN01-002-S02"""
        sessions = _sessions()
        issue = SessionIssueService(sessions)
        old = asyncio.run(issue.issue_session(USER))
        asyncio.run(issue.issue_session(USER, previous_session_id=old["session_id"]))
        with pytest.raises(UnauthorizedException):
            asyncio.run(sessions.validate(old["access"]))

    def test_return_to_outside_console_ignored(self):
        """@tc TC-LGN01-002-S04"""
        policy = ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for)
        landing = ConsoleRoutes.landing_for(AdminRole.TENANT_ADMIN)
        for bad in ("https://evil.example/x", "//evil.example", "/dashboard/../../etc", "\\\\evil"):
            assert policy.choose_redirect(AdminRole.TENANT_ADMIN, bad) == landing

    def test_cookie_flags(self):
        """@tc TC-LGN01-002-S03"""
        r = Response()
        AuthCookieUtil(SessionCookiePresenter(SessionCookieService())).set_session(r, {"access": "a", "refresh": "b"})
        for k, v in r.raw_headers:
            if k == b"set-cookie" and b"step1" not in v:
                low = v.decode().lower()
                assert "httponly" in low and "secure" in low and "samesite=strict" in low

    def test_bad_code_400(self):
        """@tc TC-LGN01-002-S05"""
        for bad in ("12345", "1234567", "12a456", "", " 123456", "١٢٣٤٥٦"):
            with pytest.raises(ValidationError):
                CodeRequestSchema(code=bad)

    def test_route_right_code_sets_session_cookies_and_redirect(self):
        """@tc TC-LGN01-002-J01"""
        k = AuthAppKit()
        k.login()
        r = k.submit(return_to="/employees")
        assert r.status_code == 200 and r.json()["redirect_to"] == "/employees" and len(k.sessions_repo.rows) == 1

    def test_route_locked_refused_with_right_code(self):
        """@tc TC-LGN01-002-S02"""
        k = AuthAppKit()
        k.login()
        k.user.status = "locked"
        r = k.submit()
        assert r.status_code == 401 and r.json()["code"] == "INVALID_CREDENTIALS" and not k.sessions_repo.rows

    def test_route_wrong_code_counts_one_failure(self):
        """@tc TC-LGN01-002-P02"""
        k = AuthAppKit()
        k.login()
        k.submit("000000" if k.code() != "000000" else "111111")
        assert k.user.failed_count == 1
