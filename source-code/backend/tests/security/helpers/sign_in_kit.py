"""
@file     tests/security/helpers/sign_in_kit.py
@module   Session and credentials
@description
  Builds a SignInService from in-memory parts for the unit and security tests.
  In plain words: one call gives the service and every part the tests need to look at.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/sign_in_kit.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016, US-SEC01-014, US-SEC01-015
@subtask  ST-SEC01-016-BE-06
"""

import asyncio
import base64
from types import SimpleNamespace

import pyotp
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.accounts.policies.account_lock_policy import AccountLockPolicy
from libs.accounts.policies.mfa_requirement_policy import MfaRequirementPolicy
from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.mfa_service import STEP_SECONDS, MfaService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.session_service import SessionService
from libs.accounts.services.sign_in_service import SignInService
from libs.cache import ChallengeCacheService, InMemoryCacheStore, RateLimitService
from libs.common import FakeClock, SecretCipherService, SecureTokenService
from libs.observability import MetricsService
from tests.security.helpers.memory_account_stores import MemoryUsers
from tests.security.helpers.memory_key_repository import AuditCollector
from tests.security.helpers.memory_mfa_repository import MemoryMfaRepository
from tests.security.helpers.memory_session_repository import MemorySessionRepository

KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
RIGHT_WORDS = "violet-Lantern-47-river"
NAME = "asha@example.test"
ADDRESS = "203.0.113.7"
FAST = SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1,
                        secret_cipher_key=SecretStr(KEY))


class _Tick:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def run(coro):
    return asyncio.run(coro)


def build(store=None):
    """Returns a namespace: service, users, sessions, audit, clock, tick, mfa, challenges, lock, hasher."""
    clock, tick, store = FakeClock(), _Tick(), store or InMemoryCacheStore()
    users, sessions, audit = MemoryUsers(), MemorySessionRepository(), AuditCollector()
    hasher = PasswordHashService(FAST)
    lock = AccountLockPolicy(users, clock)
    tokens = SecureTokenService()
    session_service = SessionService(sessions, tokens, SessionTimePolicy(), clock)
    mfa = MfaService(MemoryMfaRepository(), SecretCipherService(FAST), clock)
    challenges = ChallengeCacheService(store)
    limiter = RateLimitService(store, SecuritySettings(environment="test"), tick)
    service = SignInService(users, hasher, lock, session_service, MfaRequirementPolicy(FAST), mfa, challenges, limiter, audit,
                            MetricsService(), tokens, clock)
    return SimpleNamespace(service=service, users=users, sessions=sessions, audit=audit, clock=clock, tick=tick, mfa=mfa,
                           challenges=challenges, lock=lock, hasher=hasher, session_service=session_service)


def add_user(kit, name=NAME, role="20002", status="active"):
    """An account with the standard password; role 20002 (viewer) needs no second proof, 10001 and 20001 do."""
    return kit.users.add(name, kit.hasher.hash(RIGHT_WORDS), role=role, status=status)


def enrol(kit, user):
    """Enrols and confirms a second factor; returns the seed. The clock moves one step so the next code is a new step."""
    secret = run(kit.mfa.begin_enrolment(user.id, user.username))["secret"]
    assert run(kit.mfa.confirm_enrolment(user.id, code(secret, kit.clock)))
    kit.clock.advance(seconds=STEP_SECONDS)
    return secret


def code(secret, clock, step_offset=0):
    return pyotp.TOTP(secret).at(clock.now_utc().timestamp() + step_offset * STEP_SECONDS)
