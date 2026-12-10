"""
@file     libs/accounts/services/test_failed_attempt_service.py
@module   Access control
@description
  Tests of FailedAttemptService.
  In plain words: the lock comes at the limit, once, and success clears the counter.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-01
@contract -
"""
import asyncio

from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.failed_attempt_service import FailedAttemptService
from libs.audit import InMemoryAuditWriter
from libs.common import FakeClock
from tests.security.helpers.memory_admin_user_repository import MemoryAdminUserRepository


class Store:
    def __init__(self, values=None):
        self.values = values

    async def read(self):
        return self.values

    async def write(self, values):
        self.values = values


def _kit(limit=None, on_locked=None):
    repo, audit = MemoryAdminUserRepository(), InMemoryAuditWriter()
    settings = AuthSettingsService(Store({"lock_limit": limit} if limit else None), audit)
    user = repo.add("a@x.org", "h")
    return FailedAttemptService(repo, settings, AuthAuditService(audit), FakeClock(), on_locked), repo, user, audit


def run(c):
    return asyncio.run(c)


class TestFailedAttemptService:
    def test_attempts_left_count_down_and_the_fifth_locks(self):
        """@tc TC-LGN01-003-P01"""
        svc, _repo, user, audit = _kit()
        left = [run(svc.register_failure(user))["attempts_left"] for _ in range(4)]
        assert left == [4, 3, 2, 1] and not svc.is_locked(user)
        last = run(svc.register_failure(user))
        assert last == {"locked": True, "attempts_left": 0} and svc.is_locked(user) and user.locked_at is not None
        assert [e["details"]["event"] for e in audit.entries] == ["locked"]

    def test_the_limit_comes_from_the_settings(self):
        """@tc TC-LGN01-003-J01"""
        svc, _, user, _ = _kit(limit=3)
        run(svc.register_failure(user)); run(svc.register_failure(user))
        assert run(svc.register_failure(user))["locked"] is True

    def test_a_failure_after_the_lock_is_audited_once_only(self):
        """@tc TC-LGN01-003-J02"""
        svc, _, user, audit = _kit(limit=3)
        for _ in range(6):
            run(svc.register_failure(user))
        assert len(audit.entries) == 1

    def test_the_recovery_notice_goes_once_at_the_lock_and_never_before(self):
        """@tc TC-LGN01-017-J04"""
        told = []

        async def notice(user):
            told.append(user.username)

        svc, _, user, _ = _kit(limit=3, on_locked=notice)
        run(svc.register_failure(user)); run(svc.register_failure(user))
        assert told == []
        for _ in range(3):
            run(svc.register_failure(user))
        assert told == ["a@x.org"]

    def test_a_notice_that_fails_does_not_change_the_lock(self):
        """@tc TC-LGN01-017-S01"""
        async def broken(user):
            raise RuntimeError("mail down")

        svc, _, user, _ = _kit(limit=3, on_locked=broken)
        run(svc.register_failure(user)); run(svc.register_failure(user))
        assert run(svc.register_failure(user)) == {"locked": True, "attempts_left": 0} and svc.is_locked(user)

    def test_success_clears_the_counter(self):
        """@tc TC-LGN01-003-P02"""
        svc, _, user, _ = _kit()
        run(svc.register_failure(user)); run(svc.register_failure(user))
        run(svc.register_success(user))
        assert user.failed_count == 0 and run(svc.register_failure(user))["attempts_left"] == 4

    def test_a_locked_account_is_seen_as_locked(self):
        """@tc TC-LGN01-003-S01"""
        svc, repo, user, _ = _kit(limit=3)
        for _ in range(3):
            run(svc.register_failure(user))
        assert svc.is_locked(repo.users[user.id])
