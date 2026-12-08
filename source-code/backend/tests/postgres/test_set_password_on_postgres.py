"""
@file     tests/postgres/test_set_password_on_postgres.py
@module   Session and credentials
@description
  Runs the set-password step against PostgreSQL 16 through the real unit of work.
  In plain words: the link used, the new hash and the history rows are one transaction; a failure in the last write leaves the old password and the open link.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-03
"""
import asyncio
import hashlib
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from pydantic import SecretStr
from sqlalchemy import create_engine, text

from config.security_settings import SecuritySettings
from libs.accounts import (
    FlowValueService,
    InvitationLinkDatabaseRepository,
    PasswordHistoryDatabaseRepository,
    PasswordPolicy,
    PasswordService,
    SetPasswordService,
    UserDatabaseRepository,
)
from libs.accounts.services.password_hash_service import PasswordHashService
from libs.cache import InMemoryCacheStore
from libs.common import ClockService, SecureTokenService
from libs.database import UnitOfWorkService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
HASHER = PasswordHashService(SecuritySettings(environment="test", password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1, secret_cipher_key=SecretStr("k" * 44)))
OLD, NEW = "old-pass-phrase-" + MARK + "-1", "brand-new-pass-phrase-7"


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


class _Audit:
    def __init__(self):
        self.events = []

    async def record_password_set(self, user_id, tenant_id):
        self.events.append(user_id)


class _History(PasswordHistoryDatabaseRepository):
    """Fails on its second write (the new hash joining the history) when told to."""

    def __init__(self, session, fail):
        super().__init__(session)
        self._fail, self._adds = fail, 0

    async def add(self, user_id, password_hash):
        self._adds += 1
        if self._fail and self._adds == 2:
            raise RuntimeError("history write failed")
        await super().add(user_id, password_hash)


@pytest.fixture
def owner():
    engine = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
    yield engine
    with engine.begin() as c:
        c.execute(text("DELETE FROM invitation_links WHERE token_hash LIKE :m"), {"m": MARK + "%"})
        c.execute(text("DELETE FROM password_history WHERE user_id IN (SELECT id FROM admin_users WHERE username LIKE :m)"), {"m": "%" + MARK + "%"})
        c.execute(text("DELETE FROM admin_users WHERE username LIKE :m"), {"m": "%" + MARK + "%"})


def _person(owner, suffix):
    user, link = uuid.uuid4(), uuid.uuid4()
    with owner.begin() as c:
        c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code) VALUES (:i, :u, :h, '10001')"),
                  {"i": str(user), "u": f"pw-{suffix}-{MARK}@example.test", "h": HASHER.hash(OLD)})
        c.execute(text("INSERT INTO invitation_links (id, user_id, purpose, token_hash, expires_at) VALUES (:i, :u, 'reset', :h, :e)"),
                  {"i": str(link), "u": str(user), "h": MARK + hashlib.sha256(suffix.encode()).hexdigest()[:40], "e": datetime.now(UTC) + timedelta(days=1)})
    return user, link


def _set(factory, user, link, fail_history):
    clock, audit = ClockService(), _Audit()
    flow = FlowValueService(InMemoryCacheStore(), SecureTokenService())

    def bound(session):
        writer = PasswordService(UserDatabaseRepository(session), _History(session, fail_history), None, PasswordPolicy(HASHER), HASHER, clock, None)
        return UserDatabaseRepository(session), InvitationLinkDatabaseRepository(session), writer

    service = SetPasswordService(flow, None, None, None, audit, clock, UnitOfWorkService(factory), bound)
    return (lambda: service.set_password(flow.issue(link, user, "reset"), NEW)), audit


class TestSetPasswordOnPostgres:
    """
    @class TestSetPasswordOnPostgres
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-03
    In plain words: all or nothing on the real database.
    """

    def _state(self, owner, user, link):
        with owner.connect() as c:
            used = c.execute(text("SELECT used_at FROM invitation_links WHERE id = :i"), {"i": str(link)}).scalar()
            hashed = c.execute(text("SELECT password_hash FROM admin_users WHERE id = :u"), {"u": str(user)}).scalar()
            rows = c.execute(text("SELECT count(*) FROM password_history WHERE user_id = :u"), {"u": str(user)}).scalar()
        return used, hashed, rows

    def test_the_link_the_hash_and_the_history_are_written_together(self, owner):
        """@tc TC-LGN01-008-P01"""
        user, link = _person(owner, "ok")
        factory = create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip())  # the pre-sign-in unit of work runs on the platform connection
        go, audit = _set(factory, user, link, False)
        assert run(go()) == {"next_step": "sign_in"}
        used, hashed, rows = self._state(owner, user, link)
        assert used is not None and HASHER.verify(NEW, hashed) and rows == 2 and audit.events == [user]

    def test_a_failure_in_the_last_write_leaves_the_old_password_and_the_open_link(self, owner):
        """@tc TC-LGN01-008-S01"""
        user, link = _person(owner, "bad")
        factory = create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip())  # the pre-sign-in unit of work runs on the platform connection
        go, audit = _set(factory, user, link, True)
        with pytest.raises(Exception):  # noqa: B017 - the unit of work hides the inner text behind the standard error
            run(go())
        used, hashed, rows = self._state(owner, user, link)
        assert used is None and HASHER.verify(OLD, hashed) and rows == 0 and audit.events == []
