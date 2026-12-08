"""
@file     tests/api/auth_app_kit.py
@module   Tests
@description
  Builds a small admin app with the real sign-in services over memory stores (tests only).
  In plain words: one call gives a client, the seeded administrator, and the pieces to look at.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-13
@contract -
"""
import asyncio
import base64

import pyotp
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import SecretStr

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.routers.auth.auth_router import build_auth_router
from apps.admin_api.routers.auth.session_router import build_session_router
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from config.console_routes import ConsoleRoutes
from config.security_settings import SecuritySettings
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.accepted_code_service import AcceptedCodeService
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.code_step_service import CodeStepService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.login_flow_service import LoginFlowService
from libs.accounts.services.mfa_service import STEP_SECONDS, MfaService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.session_cookie_service import SessionCookieService
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.session_lifecycle_service import SessionLifecycleService
from libs.accounts.services.session_service import SessionService
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.audit import InMemoryAuditWriter
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import FakeClock, SecretCipherService, SecureTokenService
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository
from tests.security.helpers.memory_session_repository import MemorySessionRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
WRONG = "not-the-" + "right-one"
USERNAME, PASSWORD = "asha@example.test", "Correct-Horse-Battery-9!"


class _NoSettings:
    async def read(self):
        return None

    async def write(self, values):
        pass


class AuthAppKit:
    """
    @class AuthAppKit
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-13
    In plain words: `client` is a test client for https; `code()` gives the current right code; the stores are open to look at.
    @dependencies the sign-in services and memory stores
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-13 | no contract
    """

    def __init__(self, role: int = 20001) -> None:
        self.clock, self.cache, self.audit = FakeClock(), InMemoryCacheStore(), InMemoryAuditWriter()
        self.repo, self.sessions_repo = MemoryAdminUserRepository(), MemorySessionRepository()
        hasher = PasswordHashService()
        self.user = self.repo.add(USERNAME, hasher.hash(PASSWORD), role_code=role)
        cipher = SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY)))
        mfa = MfaService(MemoryMfaRepository(), cipher, self.clock)
        self.secret = asyncio.run(mfa.begin_enrolment(self.user.id, USERNAME))["secret"]
        assert asyncio.run(mfa.confirm_enrolment(self.user.id, self.code()))
        self.clock.advance(seconds=STEP_SECONDS)
        audit = AuthAuditService(self.audit)
        settings = AuthSettingsService(_NoSettings(), self.audit)
        failed = FailedAttemptService(self.repo, settings, audit, self.clock)
        tokens, limiter = StepOneTokenService(self.cache), RateLimitService(self.cache)
        self.sessions = SessionService(self.sessions_repo, SecureTokenService(), SessionTimePolicy(), self.clock)
        login = LoginFlowService(self.repo, hasher, tokens, failed, audit, settings, limiter, self.cache)
        code = CodeStepService(tokens, self.repo, mfa, AcceptedCodeService(self.cache), failed, SessionIssueService(self.sessions),
                               ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for), audit, limiter)
        app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
        ErrorPresenter.register(app)
        app.include_router(build_auth_router(login, code, AuthCookieUtil(SessionCookiePresenter(SessionCookieService()))))
        self.lifecycle = SessionLifecycleService(self.sessions, self.repo, settings, audit, self.clock)

        async def tenant_of(user_id):
            return None

        names = lambda kind: SessionCookieService().attributes(kind)["name"]
        app.include_router(build_session_router(self.lifecycle, self.sessions, AuthCookieUtil(SessionCookiePresenter(SessionCookieService())), names, tenant_of))
        self.client = TestClient(app, base_url="https://testserver")

    def code(self, offset: int = 0) -> str:
        return pyotp.TOTP(self.secret).at(self.clock.now_utc().timestamp() + offset * STEP_SECONDS)

    def login(self, username: str = USERNAME, password: str = PASSWORD):
        return self.client.post("/admin/v1/auth/login", json={"username": username, "password": password})

    def submit(self, code: str | None = None, **extra):
        return self.client.post("/admin/v1/auth/code", json={"code": code or self.code(), **extra})
