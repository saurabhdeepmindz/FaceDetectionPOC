"""
@file     tests/postgres/test_per_call_repository_on_postgres.py
@module   Input handling
@description
  Runs the per-call repository against PostgreSQL 16.
  In plain words: a good call is committed and visible to others; a failed call leaves nothing behind.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-04
"""
import asyncio
import hashlib
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.accounts import InvitationLinkDatabaseRepository, InvitationLinkModel
from libs.database import PerCallRepositoryService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


class _AddThenFail(InvitationLinkDatabaseRepository):
    async def add_then_fail(self, link):
        await self.add(link)
        raise RuntimeError("the call failed after writing")


@pytest.fixture
def owner():
    engine, user = create_engine(os.environ["FDAPI_PG_OWNER_URL"]), uuid.uuid4()
    with engine.begin() as c:
        c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code) VALUES (:i, :u, 'x', '10001')"), {"i": str(user), "u": f"percall-{MARK}@example.test"})
    yield engine, user
    with engine.begin() as c:
        c.execute(text("DELETE FROM invitation_links WHERE user_id = :u"), {"u": str(user)})
        c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(user)})


def _link(user, tag):
    now = datetime.now(UTC)
    digest = hashlib.sha256(f"{MARK}{tag}".encode()).hexdigest()
    return InvitationLinkModel(id=uuid.uuid4(), user_id=user, purpose="invitation", token_hash=digest, expires_at=now + timedelta(days=1), created_at=now)


def _count(engine, user):
    with engine.connect() as c:
        return c.execute(text("SELECT count(*) FROM invitation_links WHERE user_id = :u"), {"u": str(user)}).scalar()


class TestPerCallRepositoryOnPostgres:
    """
    @class TestPerCallRepositoryOnPostgres
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-04
    In plain words: commit on a good call, rollback on a failed one, on the real database.
    """

    def test_a_good_call_is_committed_and_found_by_the_next_call(self, owner):
        """@tc -"""
        engine, user = owner
        repo = PerCallRepositoryService(create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip()), InvitationLinkDatabaseRepository)
        link = _link(user, "good")

        async def work():
            await repo.add(link)
            return await repo.get_by_hash(link.token_hash)

        assert run(work()).id == link.id and _count(engine, user) == 1

    def test_a_failed_call_leaves_nothing_behind(self, owner):
        """@tc -"""
        engine, user = owner
        repo = PerCallRepositoryService(create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip()), _AddThenFail)
        with pytest.raises(RuntimeError):
            run(repo.add_then_fail(_link(user, "bad")))
        assert _count(engine, user) == 0
