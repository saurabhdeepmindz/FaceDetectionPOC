"""
@file     libs/accounts/policies/test_account_lock_policy.py
@module   Session and credentials
@description
  Tests of AccountLockPolicy.
  In plain words: five wrong tries lock; time does not unlock; a good sign-in or an unlock clears the count.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/test_account_lock_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-03
"""

import asyncio
import uuid

from libs.accounts.policies.account_lock_policy import LOCK_AFTER, AccountLockPolicy
from libs.common import FakeClock
from tests.security.helpers.memory_account_stores import MemoryUsers


def _run(coro):
    return asyncio.run(coro)


def _kit():
    users, clock = MemoryUsers(), FakeClock()
    return AccountLockPolicy(users, clock), users, clock, users.add("asha@example.test", "hash")


class TestAccountLockPolicy:
    """
    @class TestAccountLockPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-03
    In plain words: the unit tests of the lock policy.
    """

    def test_tc_sec01_014_s01(self):
        """
        @tc TC-SEC01-014-S01
        @story US-SEC01-014
        @ac AC-SEC01-014-01
        In plain words: the fifth wrong try locks the account; later tries and a year do not open it; an unlock does.
        """
        policy, _, clock, user = _kit()
        results = [_run(policy.register_failure(user)) for _ in range(LOCK_AFTER)]
        assert results == [False] * 4 + [True] and policy.is_locked(user)
        clock.advance(days=365)
        assert policy.is_locked(user)
        _run(policy.unlock(user))
        assert not policy.is_locked(user) and user.failed_count == 0

    def test_a_good_sign_in_clears_the_count(self):
        policy, _, _, user = _kit()
        for _ in range(4):
            _run(policy.register_failure(user))
        _run(policy.register_success(user))
        assert user.failed_count == 0
        assert [_run(policy.register_failure(user)) for _ in range(4)] == [False] * 4

    def test_a_locked_account_is_not_cleared_by_a_good_password(self):
        policy, _, _, user = _kit()
        for _ in range(LOCK_AFTER):
            _run(policy.register_failure(user))
        _run(policy.register_success(user))
        assert policy.is_locked(user) and user.failed_count == LOCK_AFTER

    def test_a_status_of_locked_counts_and_an_unknown_user_is_not_locked_by_a_failure(self):
        policy, users, _, _ = _kit()
        other = users.add("b@example.test", "hash", status="locked")
        assert policy.is_locked(other)
        ghost = type("Ghost", (), {"id": uuid.uuid4(), "locked_at": None, "status": "active"})()
        assert _run(policy.register_failure(ghost)) is False

    def test_the_limit_can_be_set_and_is_five_by_default(self):
        assert LOCK_AFTER == 5
        users, clock = MemoryUsers(), FakeClock()
        user = users.add("c@example.test", "hash")
        assert [_run(AccountLockPolicy(users, clock, 2).register_failure(user)) for _ in range(2)] == [False, True]
