"""
@file     libs/accounts/services/test_host_unlock_service.py
@module   Accounts
@description
  Tests of HostUnlockService.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-09
@contract C-LGN01-03
"""
import asyncio
from datetime import UTC, datetime

from libs.accounts.services.host_unlock_service import HostUnlockService
from tests.security.helpers.memory_account_stores import MemoryUsers

SUPER, ADMIN = 10001, 20001


class Audit:
    def __init__(self):
        self.events = []

    async def record_unlock(self, actor, target, tenant):
        self.events.append((actor, target))


def kit(role, locked):
    users, audit = MemoryUsers(), Audit()
    row = users.add("root@abc.example", "h", role=str(role), status="active")
    row.tenant_id = None
    row.locked_at = datetime(2026, 12, 8, tzinfo=UTC) if locked else None
    row.failed_count = 5 if locked else 0
    return HostUnlockService(users, audit), row, audit


class TestHostUnlockService:
    def test_a_locked_super_administrator_is_unlocked_and_audited(self):
        """@tc TC-LGN01-003-J07"""
        service, row, audit = kit(SUPER, True)
        assert asyncio.run(service.unlock_super_admin(" ROOT@abc.example ")) is True
        assert row.locked_at is None and row.failed_count == 0 and audit.events == [(row.id, row.id)]

    def test_nothing_happens_for_an_unknown_name_another_role_or_an_account_that_is_not_locked(self):
        """@tc TC-LGN01-003-E05"""
        service, row, audit = kit(SUPER, False)
        assert asyncio.run(service.unlock_super_admin("root@abc.example")) is False
        assert asyncio.run(service.unlock_super_admin("nobody@abc.example")) is False
        service, row, audit = kit(ADMIN, True)
        assert asyncio.run(service.unlock_super_admin("root@abc.example")) is False
        assert row.locked_at is not None and not audit.events
