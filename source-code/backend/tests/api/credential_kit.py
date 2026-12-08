"""
@file     tests/api/credential_kit.py
@module   Session and credentials
@description
  One app with the link check, set-password and app registration routes.
  In plain words: real services over in-memory stand-ins; the helpers make a link, walk the flow and read the cookies.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/credential_kit.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-11
@contract C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09
"""
import asyncio
import base64
from datetime import UTC, datetime

import httpx
import pyotp
from fastapi import FastAPI
from pydantic import SecretStr

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.routers.auth.credential_links_router import FLOW_COOKIE, build_credential_links_router
from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from config.console_routes import ConsoleRoutes
from config.security_settings import SecuritySettings
from libs.accounts import (
    FlowValueService,
    InvitationLinkService,
    LinkCheckService,
    MfaEnrolmentService,
    MfaSecretCipher,
    PasswordHashService,
    PasswordPolicy,
    PasswordService,
    SessionCookieService,
    SetPasswordService,
)
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.session_service import SessionService
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import FakeClock, SecretCipherService, SecureTokenService
from tests.api.link_app_kit import MemoryLinks
from tests.security.helpers.memory_account_stores import MemoryHistory, MemoryUsers
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository
from tests.security.helpers.memory_session_repository import MemorySessionRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1, secret_cipher_key=SecretStr(KEY))
OLD = "violet-Lantern-47-river"
NEW = "amber-Harbour-92-meadow"
HASHER = PasswordHashService(FAST)


class _Failures:
    """Counts failures like FailedAttemptService does, with a limit of 5."""

    def __init__(self):
        self.count, self.limit = 0, 5

    @staticmethod
    def is_locked(user):
        return user.status == "locked"

    async def register_failure(self, user):
        self.count += 1
        if self.count >= self.limit:
            user.status = "locked"
        return {"locked": self.count >= self.limit, "attempts_left": max(0, self.limit - self.count)}

    async def register_success(self, user):
        self.count = 0


class _Audit:
    def __init__(self):
        self.events = []

    async def record_password_set(self, user_id, tenant_id):
        self.events.append(("password_set", user_id))

    async def record_registration(self, user_id, tenant_id):
        self.events.append(("registration", user_id))


class CredentialKit:
    """An invited person in memory, the app and helpers: `link(purpose)`, `check`, `set_password`, `mfa_setup`, `register`."""

    def __init__(self, role="10001"):
        self.clock = FakeClock(datetime(2026, 12, 7, 10, tzinfo=UTC))
        self.store, self.links, self.users, self.history = InMemoryCacheStore(), MemoryLinks(), MemoryUsers(), MemoryHistory()
        self.user = self.users.add("asha@example.test", HASHER.hash(OLD), role=role)
        self.factors, self.sessions, self.failures, self.audit = MemoryMfaRepository(), MemorySessionRepository(), _Failures(), _Audit()
        tokens = SecureTokenService()
        self.issuer = InvitationLinkService(self.links, tokens, self.clock)
        self.flow = FlowValueService(self.store, tokens)
        check = LinkCheckService(self.links, self._person, self.flow, RateLimitService(self.store), self.clock)
        passwords = PasswordService(self.users, self.history, self.issuer, PasswordPolicy(HASHER), HASHER, self.clock, self._deliver)
        setter = SetPasswordService(self.flow, passwords, self.users, self.links, self.audit, self.clock)
        session = SessionIssueService(SessionService(self.sessions, tokens, SessionTimePolicy(), self.clock))
        enrol = MfaEnrolmentService(self.flow, MfaSecretCipher(SecretCipherService(FAST)), self.factors, self.users, session, self.failures, self.audit, self.clock, ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for), self.links)
        self.enrolment, self.setter, self.passwords = enrol, setter, passwords
        cookies = SessionCookiePresenter(SessionCookieService())
        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_credential_links_router(check, cookies, setter, enrol, AuthCookieUtil(cookies)))
        self.cookie = None

    async def _person(self, user_id):
        return user_id in self.users.rows

    async def _deliver(self, user, token):
        return None

    def link(self, purpose="invitation"):
        """A link of the purpose for the person, made the way the service makes it."""
        return asyncio.run(self.issuer.issue(self.user.id, purpose))

    def post(self, url, body=None, cookie="keep"):
        return asyncio.run(self._call(url, body, self.cookie if cookie == "keep" else cookie))

    async def _call(self, url, body, cookie):
        headers = {"Cookie": f"{FLOW_COOKIE}={cookie}"} if cookie else {}
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="https://testserver") as c:
            return await c.post("/admin/v1/auth" + url, json=body, headers=headers)

    def check(self, token):
        r = self.post("/link/check", {"token": token}, cookie=None)
        if "set-cookie" in r.headers:
            self.cookie = r.headers["set-cookie"].split("=", 1)[1].split(";", 1)[0]
        return r

    def set_password(self, new=NEW, repeat=None):
        return self.post("/password/set", {"new_password": new, "repeat_password": new if repeat is None else repeat})

    def mfa_setup(self):
        return self.post("/mfa/setup")

    def register(self, code):
        return self.post("/mfa/register", {"code": code})

    def code_for(self, secret, offset=0):
        step = int(self.clock.now_utc().timestamp()) // 30 + offset
        return pyotp.TOTP(secret).at(step * 30)

    def ready_for_app(self, purpose="invitation"):
        """Walks link check and set password; returns the app secret after the setup call."""
        assert self.check(self.link(purpose)).status_code == 200
        assert self.set_password().status_code == 200
        return self.mfa_setup().json()["secret"]
