"""
@file     libs/accounts/repositories/reset_request/test_reset_request_repository.py
@module   Accounts
@description
  Tests of the reset request store.
  In plain words: the statements the database version sends and the rules of the in-memory version.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-04
@contract C-LGN01-10
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.accounts.repositories.reset_request.database import ResetRequestDatabaseRepository
from libs.accounts.repositories.reset_request.fakes import MemoryResetRequests
from libs.accounts.repositories.session_fakes import FakeAsyncSession

NOW = datetime(2026, 12, 8, 9, 0, tzinfo=UTC)
USER, BOSS = uuid.uuid4(), uuid.uuid4()


def row(state="pending", age_days=0, user=USER):
    return ResetRequestModel(id=uuid.uuid4(), user_id=user, kind="password", state=state, requested_at=NOW - timedelta(days=age_days))


class TestDatabaseVersion:
    def test_replace_and_approve_are_single_conditional_updates(self):
        """@tc TC-LGN01-010-S02"""
        session = FakeAsyncSession(value=[uuid.uuid4()])
        repo = ResetRequestDatabaseRepository(session)
        asyncio.run(repo.replace_open_for_user(USER, NOW))
        asyncio.run(repo.mark_approved(uuid.uuid4(), BOSS, NOW, NOW - timedelta(days=7)))
        first, second = (str(s) for s in session.statements)
        assert "UPDATE reset_requests" in first and "state" in first and "RETURNING" in first
        assert "UPDATE reset_requests" in second and "requested_at >=" in second and "RETURNING" in second

    def test_add_stores_and_flushes(self):
        """@tc TC-LGN01-010-J03"""
        session = FakeAsyncSession()
        item = row()
        assert asyncio.run(ResetRequestDatabaseRepository(session).add(item)) is item and session.added == [item] and session.flushed


class TestMemoryVersion:
    def test_a_newer_request_replaces_the_open_one(self):
        """@tc TC-LGN01-010-P01"""
        repo = MemoryResetRequests()
        old = asyncio.run(repo.add(row()))
        assert asyncio.run(repo.replace_open_for_user(USER, NOW)) == 1 and old.state == "replaced"
        assert asyncio.run(repo.replace_open_for_user(USER, NOW)) == 0

    def test_approving_works_once(self):
        """@tc TC-LGN01-011-P01"""
        repo = MemoryResetRequests()
        item = asyncio.run(repo.add(row()))
        assert asyncio.run(repo.mark_approved(item.id, BOSS, NOW, NOW - timedelta(days=7))) is True
        assert asyncio.run(repo.mark_approved(item.id, BOSS, NOW, NOW - timedelta(days=7))) is False
        assert item.state == "approved" and item.approver_id == BOSS

    def test_an_old_request_is_not_approved(self):
        """@tc TC-LGN01-011-E02"""
        repo = MemoryResetRequests()
        item = asyncio.run(repo.add(row(age_days=8)))
        assert asyncio.run(repo.mark_approved(item.id, BOSS, NOW, NOW - timedelta(days=7))) is False and item.state == "pending"


class TestListPending:
    def test_only_pending_and_recent_newest_first(self):
        """@tc TC-LGN01-011-J02"""
        repo = MemoryResetRequests()
        newer, older = asyncio.run(repo.add(row(age_days=1))), asyncio.run(repo.add(row(age_days=3, user=uuid.uuid4())))
        asyncio.run(repo.add(row(state="approved")))
        asyncio.run(repo.add(row(age_days=9, user=uuid.uuid4())))
        got = asyncio.run(repo.list_pending(NOW - timedelta(days=7), 10))
        assert got == [newer, older] and asyncio.run(repo.list_pending(NOW - timedelta(days=7), 1)) == [newer]

    def test_the_database_version_filters_on_state_and_age_and_limits(self):
        """@tc TC-LGN01-011-J02"""
        session = FakeAsyncSession(value=[])
        asyncio.run(ResetRequestDatabaseRepository(session).list_pending(NOW, 50))
        sql = str(session.statements[0])
        assert "reset_requests.state" in sql and "requested_at >=" in sql and "ORDER BY" in sql and "LIMIT" in sql
