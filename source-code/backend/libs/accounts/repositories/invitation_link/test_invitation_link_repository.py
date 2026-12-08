"""
@file     libs/accounts/repositories/invitation_link/test_invitation_link_repository.py
@module   Session and credentials
@description
  Supporting tests of the link store and its model: table shape, bound parameters, one-step use.
  In plain words: the link table holds hashes only, and using a link is one conditional update.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

import libs.accounts.repositories.invitation_link as door
from libs.accounts.models.invitation_link_model import PURPOSES, InvitationLinkModel
from libs.accounts.repositories.invitation_link import (
    InvitationLinkDatabaseRepository,
    InvitationLinkRepository,
)
from libs.accounts.repositories.session_fakes import FakeAsyncSession

USER = uuid.UUID("66666666-6666-4666-8666-666666666666")
NOW = datetime(2026, 12, 7, 12, 0, tzinfo=UTC)


class TestInvitationLinkRepository:
    """
    @class TestInvitationLinkRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_the_door_lists_both_names(self):
        """
        @tc -
        @story US-SEC01-014
        """
        assert sorted(door.__all__) == ["InvitationLinkDatabaseRepository", "InvitationLinkRepository"]
        assert issubclass(InvitationLinkDatabaseRepository, InvitationLinkRepository)

    def test_the_table_holds_a_hash_and_no_column_can_hold_the_token(self):
        """
        @tc -
        @story US-SEC01-014
        """
        columns = InvitationLinkModel.__table__.columns
        assert {c.name for c in columns} == {"id", "user_id", "purpose", "token_hash", "expires_at", "used_at", "cancelled_at", "created_at"}
        assert columns["token_hash"].type.length == 64 and columns["token_hash"].unique
        assert PURPOSES == ("invitation", "reset", "mfa_reset", "both")

    def test_mark_used_is_one_conditional_update_with_bound_values(self):
        """
        @tc -
        @story US-SEC01-014
        In plain words: open, not cancelled and not expired are all checked in the same statement that sets the use time.
        """
        session = FakeAsyncSession(rowcount=1)
        repo = InvitationLinkDatabaseRepository(session)
        assert asyncio.run(repo.mark_used(USER, NOW)) is True
        sql = session.last_sql().lower()
        assert sql.startswith("update invitation_links set used_at=")
        for part in ("used_at is null", "cancelled_at is null", "expires_at >"):
            assert part in sql
        assert USER in session.last_params().values() and NOW in session.last_params().values()
        assert len(session.statements) == 1

    def test_a_second_use_is_false(self):
        """
        @tc -
        @story US-SEC01-014
        """
        assert asyncio.run(InvitationLinkDatabaseRepository(FakeAsyncSession(rowcount=0)).mark_used(USER, NOW)) is False

    def test_cancel_open_touches_only_open_links_of_that_user_and_counts_them(self):
        """
        @tc -
        @story US-SEC01-014
        """
        session = FakeAsyncSession(rowcount=2)
        assert asyncio.run(InvitationLinkDatabaseRepository(session).cancel_open(USER, NOW)) == 2
        sql = session.last_sql().lower()
        assert "where invitation_links.user_id =" in sql and "used_at is null" in sql and "cancelled_at is null" in sql
        assert asyncio.run(InvitationLinkDatabaseRepository(FakeAsyncSession(rowcount=None)).cancel_open(USER, NOW)) == 0

    def test_lookup_by_hash_binds_the_value_and_add_flushes(self):
        """
        @tc -
        @story US-SEC01-014
        """
        session = FakeAsyncSession(value=None)
        repo = InvitationLinkDatabaseRepository(session)
        hostile = "x'; drop table invitation_links; --"
        assert asyncio.run(repo.get_by_hash(hostile)) is None
        assert hostile not in session.last_sql() and hostile in session.last_params().values()
        link = InvitationLinkModel(id=uuid.uuid4(), user_id=USER, purpose="reset", token_hash="a" * 64, expires_at=NOW)
        assert asyncio.run(repo.add(link)) is link and session.added == [link] and session.flushed

    def test_the_contract_cannot_be_used_without_the_four_methods(self):
        """
        @tc -
        @story US-SEC01-014
        """
        with pytest.raises(TypeError):
            InvitationLinkRepository()
