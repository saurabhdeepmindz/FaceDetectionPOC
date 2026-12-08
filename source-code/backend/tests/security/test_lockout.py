"""
@file     tests/security/test_lockout.py
@module   Session and credentials
@description
  Security test of AC-SEC-PLT-36 (TC-SEC01-014-S01): the fifth wrong sign-in in a row locks the account until an administrator unlocks it.
  In plain words: five wrong tries lock the account; waiting does not unlock it; a good sign-in or an unlock clears the count.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_lockout.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-10
"""
import asyncio
import uuid
from datetime import UTC, datetime

from libs.accounts.repositories.session_fakes import FakeAsyncSession
from libs.accounts.repositories.user import UserDatabaseRepository
from libs.common import FakeClock
from tests.security.helpers.memory_account_stores import MemoryUsers

LOCK_AFTER = 5


def _run(coro):
    return asyncio.run(coro)


class TestLockout:
    """
    @class TestLockout
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-10
    @owasp A07 AC-SEC-PLT-36
    In plain words: the security tests of the lock-out (TC-SEC01-014-S01).
    """

    def test_fifth_wrong_attempt_locks_until_admin_unlocks(self):
        """
        @tc TC-SEC01-014-S01
        @story US-SEC01-014
        @ac AC-SEC01-014-01
        In plain words: four wrong tries leave the account open, the fifth locks it, later tries and the passing of time do not unlock it, an unlock does.
        """
        users, clock = MemoryUsers(), FakeClock()
        user = users.add("asha@example.test", "hash")
        for _ in range(LOCK_AFTER - 1):
            _run(users.save_failure(user.id, clock.now_utc(), LOCK_AFTER))
        assert user.failed_count == 4 and user.locked_at is None
        _run(users.save_failure(user.id, clock.now_utc(), LOCK_AFTER))
        locked_at = user.locked_at
        assert user.failed_count == 5 and locked_at == clock.now_utc()
        clock.advance(days=30)
        _run(users.save_failure(user.id, clock.now_utc(), LOCK_AFTER))
        assert user.locked_at == locked_at  # the first lock time stays
        clock.advance(days=365)
        assert user.locked_at is not None  # nothing but an unlock clears it
        _run(users.reset_failures(user.id))
        assert (user.failed_count, user.locked_at) == (0, None)

    def test_the_database_counts_and_locks_in_one_statement(self):
        """
        @tc TC-SEC01-014-S01
        @story US-SEC01-014
        @ac AC-SEC01-014-01
        In plain words: two tries at the same moment cannot both read 4 and write 5: the count is added inside the update.
        """
        session = FakeAsyncSession(value=None)
        _run(UserDatabaseRepository(session).save_failure(uuid.uuid4(), datetime(2026, 12, 7, tzinfo=UTC), LOCK_AFTER))
        assert len(session.statements) == 1
        sql = session.last_sql().lower()
        assert sql.startswith("update admin_users set") and "failed_count=(admin_users.failed_count + " in sql and "case when" in sql and "locked_at" in sql
        assert LOCK_AFTER in session.last_params().values()

    def test_a_good_sign_in_clears_the_count_and_an_unknown_user_is_a_no_op(self):
        """
        @tc TC-SEC01-014-S01
        @story US-SEC01-014
        @ac AC-SEC01-014-01
        """
        users, clock = MemoryUsers(), FakeClock()
        user = users.add("asha@example.test", "hash")
        for _ in range(3):
            _run(users.save_failure(user.id, clock.now_utc(), LOCK_AFTER))
        _run(users.reset_failures(user.id))
        for _ in range(LOCK_AFTER - 1):
            _run(users.save_failure(user.id, clock.now_utc(), LOCK_AFTER))
        assert user.locked_at is None  # the earlier three did not carry over
        assert _run(users.save_failure(uuid.uuid4(), clock.now_utc(), LOCK_AFTER)) is None

    def test_the_policy_locks_on_the_fifth_and_the_admin_unlock_opens_it(self):
        """
        @tc TC-SEC01-014-S01
        @story US-SEC01-014
        @ac AC-SEC01-014-01
        In plain words: through the real policy, a locked account is locked whatever the time, and a good sign-in does not open it.
        """
        from libs.accounts.policies.account_lock_policy import AccountLockPolicy

        users, clock = MemoryUsers(), FakeClock()
        policy, user = AccountLockPolicy(users, clock), users.add("asha@example.test", "hash")
        for _ in range(LOCK_AFTER):
            _run(policy.register_failure(user))
        clock.advance(days=30)
        _run(policy.register_success(user))
        assert policy.is_locked(user)
        _run(users.reset_failures(user.id))  # what UserService.unlock_account does
        assert not policy.is_locked(user)
