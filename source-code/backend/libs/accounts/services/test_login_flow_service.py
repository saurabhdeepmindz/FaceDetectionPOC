"""
@file     libs/accounts/services/test_login_flow_service.py
@module   Access control
@description
  Tests of LoginFlowService.
  In plain words: the same refusal for all causes, the same shape of attempts left, a lock, a limit, no session.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-04
@contract -
"""
import asyncio
import uuid

import pytest

from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.accounts.services.login_flow_service import LoginFlowService
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.audit import InMemoryAuditWriter
from libs.cache import InMemoryCacheStore, RateLimitedException, RateLimitService
from libs.common import FakeClock
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository

HASHER = PasswordHashService()
GOOD = "Correct-Horse-Battery-9!"
HASH = HASHER.hash(GOOD)


class Store:
    async def read(self):
        return None

    async def write(self, values):
        pass


def _kit(tenant_open=None):
    repo, audit, cache = MemoryAdminUserRepository(), InMemoryAuditWriter(), InMemoryCacheStore()
    auth_audit = AuthAuditService(audit)
    failed = FailedAttemptService(repo, AuthSettingsService(Store(), audit), auth_audit, FakeClock())
    tokens = StepOneTokenService(cache)
    flow = LoginFlowService(repo, HASHER, tokens, failed, auth_audit, AuthSettingsService(Store(), audit), RateLimitService(cache), cache, tenant_open)
    return flow, repo, tokens, audit


def run(c):
    return asyncio.run(c)


def fail_of(flow, name, pw, client="c1"):
    with pytest.raises(InvalidCredentialsException) as e:
        run(flow.start_sign_in(name, pw, client))
    return e.value


class TestLoginFlowService:
    def test_right_pair_gives_a_one_time_value_for_that_account(self):
        """@tc TC-LGN01-001-P01"""
        flow, repo, tokens, audit = _kit()
        user = repo.add("a@x.org", HASH)
        token = run(flow.start_sign_in("a@x.org", GOOD, "c1"))
        assert tokens.consume(token) == str(user.id) and tokens.consume(token) is None
        assert audit.entries[-1]["details"]["event"] == "sign_in_ok"

    def test_unknown_name_and_wrong_password_look_alike(self):
        """@tc TC-LGN01-001-S01"""
        flow, repo, _, _ = _kit()
        repo.add("a@x.org", HASH)
        known, unknown = fail_of(flow, "a@x.org", "wrong-pass-1"), fail_of(flow, "nobody@x.org", "wrong-pass-1")
        assert (known.code, known.http_status, known.message, known.attempts_left) == (unknown.code, unknown.http_status, unknown.message, unknown.attempts_left) == ("INVALID_CREDENTIALS", 401, known.message, 4)

    def test_attempts_left_move_alike_for_both(self):
        """@tc TC-LGN01-001-S01"""
        flow, repo, _, _ = _kit()
        repo.add("a@x.org", HASH)
        a = [fail_of(flow, "a@x.org", "bad-pass-123", f"c{i}").attempts_left for i in range(4)]
        b = [fail_of(flow, "ghost@x.org", "bad-pass-123", f"d{i}").attempts_left for i in range(4)]
        assert a == b == [4, 3, 2, 1]

    def test_fifth_wrong_try_locks_the_account(self):
        """@tc TC-LGN01-003-P01"""
        flow, repo, _, audit = _kit()
        user = repo.add("a@x.org", HASH)
        for i in range(5):
            fail_of(flow, "a@x.org", "bad-pass-123", f"c{i}")
        assert repo.users[user.id].status == "locked" and any(e["details"]["event"] == "locked" for e in audit.entries)

    def test_a_locked_account_refuses_the_right_password_with_the_same_reply(self):
        """@tc TC-LGN01-003-S01"""
        flow, repo, _, _ = _kit()
        user = repo.add("a@x.org", HASH)
        user.status = "locked"
        locked, wrong = fail_of(flow, "a@x.org", GOOD), fail_of(flow, "nobody@x.org", GOOD)
        assert (locked.code, locked.http_status, locked.message) == (wrong.code, wrong.http_status, wrong.message)

    def test_failed_pairs_are_audited_without_the_password(self):
        """@tc TC-LGN01-006-S01"""
        flow, repo, _, audit = _kit()
        repo.add("a@x.org", HASH)
        fail_of(flow, "a@x.org", "bad-pass-123")
        assert "bad-pass-123" not in str(audit.entries) and audit.entries[-1]["details"]["event"] == "sign_in_failed"

    def test_limit_by_name_gives_429(self):
        """@tc TC-LGN01-001-S02"""
        flow, repo, _, _ = _kit()
        repo.add("a@x.org", HASH)
        for i in range(5):
            fail_of(flow, "ghost@x.org", "wrong-pass-1", f"src{i}")
        with pytest.raises(RateLimitedException):
            run(flow.start_sign_in("ghost@x.org", "wrong-pass-1", "src9"))

    def test_limit_by_source_gives_429(self):
        """@tc TC-LGN01-001-S02"""
        flow, _, _, _ = _kit()
        with pytest.raises(RateLimitedException):
            for i in range(31):
                try:
                    run(flow.start_sign_in(f"user{i}@x.org", "wrong-pass-1", "same-source"))
                except InvalidCredentialsException:
                    pass


class TestClosedTenant:
    def test_right_password_of_a_closed_tenant_gets_the_locked_refusal(self):
        """@tc TC-LGN01-004-S03"""
        async def closed(_tenant_id):
            return False

        flow, repo, tokens, audit = _kit(closed)
        repo.add("a@x.org", HASH, tenant_id=uuid.uuid4())
        err = fail_of(flow, "a@x.org", GOOD)
        assert err.reason == "tenant_closed" and err.attempts_left == 0

    def test_wrong_password_of_a_closed_tenant_looks_like_any_wrong_password(self):
        """@tc TC-LGN01-004-S04"""
        async def closed(_tenant_id):
            return False

        flow, repo, _, _ = _kit(closed)
        repo.add("a@x.org", HASH, tenant_id=uuid.uuid4())
        err = fail_of(flow, "a@x.org", "wrong-pass-1")
        assert err.reason == "wrong_password"

    def test_open_tenant_and_platform_person_sign_in(self):
        """@tc TC-LGN01-004-P02"""
        async def opened(_tenant_id):
            return True

        flow, repo, _, _ = _kit(opened)
        repo.add("a@x.org", HASH, tenant_id=uuid.uuid4())
        repo.add("p@x.org", HASH)
        assert run(flow.start_sign_in("a@x.org", GOOD, "c1")) and run(flow.start_sign_in("p@x.org", GOOD, "c2"))


class TestDisabledAccount:
    def test_right_password_of_a_disabled_account_gets_the_refusal_of_a_locked_one(self):
        """@tc TC-LGN01-004-S05"""
        flow, repo, _, audit = _kit()
        repo.add("a@x.org", HASH).status = "disabled"
        err = fail_of(flow, "a@x.org", GOOD)
        assert err.reason == "account_disabled" and err.attempts_left == 0
        assert audit.entries[-1]["details"]["reason"] == "account_disabled"

    def test_wrong_password_of_a_disabled_account_counts_like_any_other(self):
        """@tc TC-LGN01-004-S06"""
        flow, repo, _, _ = _kit()
        repo.add("a@x.org", HASH).status = "disabled"
        assert fail_of(flow, "a@x.org", "wrong-pass-1").reason == "wrong_password"
