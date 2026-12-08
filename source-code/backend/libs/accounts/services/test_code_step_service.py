"""
@file     libs/accounts/services/test_code_step_service.py
@module   Access control
@description
  Tests of CodeStepService.
  In plain words: the session comes only after step one and a right unused code; refusals; lock; return path.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-03
@contract -
"""
import asyncio
import base64
import uuid

import pyotp
import pytest
from pydantic import SecretStr

from config.console_routes import ConsoleRoutes
from config.security_settings import SecuritySettings
from libs.accounts.errors.invalid_code_exception import InvalidCodeException
from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException
from libs.accounts.policies.return_path_policy import ReturnPathPolicy
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.accepted_code_service import AcceptedCodeService
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.code_step_service import CodeStepService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.mfa_service import STEP_SECONDS, MfaService
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.session_service import SessionService
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.audit import InMemoryAuditWriter
from libs.cache import InMemoryCacheStore, RateLimitedException, RateLimitService
from libs.common import FakeClock, SecretCipherService, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository
from tests.security.helpers.memory_session_repository import MemorySessionRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()


class Store:
    async def read(self):
        return None

    async def write(self, values):
        pass


def run(c):
    return asyncio.run(c)


class Kit:
    def __init__(self, role=20001, tenant_open=None):
        self.clock, self.cache, self.audit = FakeClock(), InMemoryCacheStore(), InMemoryAuditWriter()
        self.repo = MemoryAdminUserRepository()
        self.user = self.repo.add("a@x.org", "h", role_code=role)
        cipher = SecretCipherService(SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY)))
        self.mfa = MfaService(MemoryMfaRepository(), cipher, self.clock)
        self.secret = run(self.mfa.begin_enrolment(self.user.id, "a@x.org"))["secret"]
        assert run(self.mfa.confirm_enrolment(self.user.id, self.code()))
        self.clock.advance(seconds=STEP_SECONDS)
        audit = AuthAuditService(self.audit)
        failed = FailedAttemptService(self.repo, AuthSettingsService(Store(), self.audit), audit, self.clock)
        self.sessions = SessionService(MemorySessionRepository(), SecureTokenService(), SessionTimePolicy(), self.clock)
        self.tokens = StepOneTokenService(self.cache)
        self.svc = CodeStepService(self.tokens, self.repo, self.mfa, AcceptedCodeService(self.cache), failed,
                                   SessionIssueService(self.sessions), ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for),
                                   audit, RateLimitService(self.cache), tenant_open)

    def code(self, offset=0):
        return pyotp.TOTP(self.secret).at(self.clock.now_utc().timestamp() + offset * STEP_SECONDS)

    def step_one(self):
        return self.tokens.issue(str(self.user.id))

    def go(self, code=None, return_to=None, token=None, client="c1"):
        return run(self.svc.verify_and_sign_in(token or self.step_one(), code or self.code(), return_to, client))


class TestCodeStepService:
    def test_right_code_gives_a_working_session_and_the_landing_page(self):
        """@tc TC-LGN01-002-P01"""
        k = Kit()
        out = k.go()
        assert out["redirect_to"] == ConsoleRoutes.landing_for(out["role"]) and run(k.sessions.validate(out["session"]["access"])).user_id == k.user.id
        assert k.audit.entries[-1]["details"]["event"] == "sign_in_ok"

    def test_no_or_used_step_one_is_401(self):
        """@tc TC-LGN01-002-J02"""
        k = Kit()
        with pytest.raises(UnauthorizedException):
            k.go(token="n" * 43)
        t = k.step_one()
        k.go(token=t)
        k.clock.advance(seconds=STEP_SECONDS)
        with pytest.raises(UnauthorizedException):
            k.go(token=t)

    def test_wrong_code_has_its_own_error_and_counts_one_failure(self):
        """@tc TC-LGN01-002-P02"""
        k = Kit()
        bad = "000000" if k.code() != "000000" else "111111"
        with pytest.raises(InvalidCodeException) as e:
            k.go(code=bad)
        assert e.value.attempts_left == 4 and k.user.failed_count == 1

    def test_a_used_code_is_refused(self):
        """@tc TC-LGN01-002-S01"""
        k = Kit()
        code = k.code()
        k.go(code=code)
        with pytest.raises(InvalidCodeException):
            k.go(code=code)

    def test_locked_account_is_refused_even_with_the_right_code_and_no_session(self):
        """@tc TC-LGN01-002-S02"""
        k = Kit()
        k.user.status = "locked"
        with pytest.raises(InvalidCredentialsException) as e:
            k.go()
        assert e.value.code == "INVALID_CREDENTIALS" and not k.sessions._repo.rows

    def test_fifth_wrong_code_locks(self):
        """@tc TC-LGN01-003-P02"""
        k = Kit()
        for _ in range(5):
            with pytest.raises(InvalidCodeException):
                k.go(code="000001" if k.code() != "000001" else "000002")
        assert k.user.status == "locked"

    def test_return_page_is_used_only_when_the_role_may_open_it(self):
        """@tc TC-LGN01-002-S04"""
        k = Kit(role=20001)
        landing = ConsoleRoutes.landing_for(k.go()["role"])
        k.clock.advance(seconds=STEP_SECONDS)
        assert k.go(return_to="/employees")["redirect_to"] == "/employees"
        k.clock.advance(seconds=STEP_SECONDS)
        assert k.go(return_to="/platform/tenants")["redirect_to"] == landing
        k.clock.advance(seconds=STEP_SECONDS)
        assert k.go(return_to="https://evil.example")["redirect_to"] == landing

    def test_success_clears_earlier_failures(self):
        """@tc TC-LGN01-003-P02"""
        k = Kit()
        k.user.failed_count = 3
        k.go()
        assert k.user.failed_count == 0

    def test_limit_by_source_gives_429(self):
        """@tc TC-LGN01-002-S05"""
        k = Kit()
        with pytest.raises(RateLimitedException):
            for _ in range(11):
                try:
                    k.go(token="x" * 43, client="same")
                except UnauthorizedException:
                    pass


class TestClosedTenant:
    def test_closed_tenant_gets_the_locked_refusal_and_no_session(self):
        """@tc TC-LGN01-004-S02"""
        async def closed(_tenant_id):
            return False

        k = Kit(tenant_open=closed)
        k.user.tenant_id = uuid.uuid4()
        with pytest.raises(InvalidCredentialsException) as e:
            k.go()
        assert e.value.reason == "tenant_closed" and e.value.attempts_left == 0
        assert k.audit.entries[-1]["details"]["reason"] == "tenant_closed"

    def test_open_tenant_signs_in(self):
        """@tc TC-LGN01-004-P01"""
        async def opened(_tenant_id):
            return True

        k = Kit(tenant_open=opened)
        k.user.tenant_id = uuid.uuid4()
        assert k.go()["session"]


class TestDisabledAccount:
    def test_a_person_disabled_between_the_two_steps_gets_no_session(self):
        """@tc TC-LGN01-004-S07"""
        k = Kit()
        token = k.step_one()
        k.user.status = "disabled"
        with pytest.raises(InvalidCredentialsException) as e:
            k.go(token=token)
        assert e.value.reason == "account_disabled" and e.value.attempts_left == 0
