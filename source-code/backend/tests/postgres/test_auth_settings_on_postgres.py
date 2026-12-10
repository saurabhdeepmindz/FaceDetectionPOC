"""
@file     tests/postgres/test_auth_settings_on_postgres.py
@module   Access control
@description
  PostgreSQL tests of the saved sign-in settings.
  In plain words: the platform role writes the lock limit and the idle minutes, the application role may only read them, and a name that is not a setting is refused by the table.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-07
@contract C-LGN01-05
@owasp   A01 A05
"""
import asyncio
import os
import sys

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from libs.accounts import AuthSettingsDatabaseRepository, AuthSettingsService
from libs.audit import InMemoryAuditWriter
from libs.database import PerCallRepositoryService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


@pytest.fixture()
def owner():
    engine = create_engine(_url("OWNER"))
    with engine.begin() as c:
        c.execute(text("DELETE FROM platform_auth_settings"))
    yield engine
    with engine.begin() as c:
        c.execute(text("DELETE FROM platform_auth_settings"))


class TestAuthSettingsOnPostgres:
    def test_the_platform_role_writes_and_the_application_role_reads(self, owner):
        """@tc TC-LGN01-005-P01"""
        audit = InMemoryAuditWriter()
        writer = AuthSettingsService(PerCallRepositoryService(create_session_factory(_url("PLATFORM")), AuthSettingsDatabaseRepository), audit)
        reader = AuthSettingsService(PerCallRepositoryService(create_session_factory(_url("APP")), AuthSettingsDatabaseRepository), audit)

        async def flow():
            first = await reader.current()
            done = await writer.record_if_changed("s-1", {"lock_limit": 9})
            again = await writer.record_if_changed("s-1", {"lock_limit": 9, "idle_minutes": 40})
            return first, done, again, await reader.current()

        first, done, again, now = run(flow())
        assert first == {"lock_limit": 5, "idle_minutes": 15} and set(done) == {"lock_limit"} and set(again) == {"idle_minutes"} and now == {"lock_limit": 9, "idle_minutes": 40}
        with owner.begin() as c:
            assert c.execute(text("SELECT updated_by FROM platform_auth_settings WHERE name = 'lock_limit'")).scalar_one() == "s-1"

    def test_the_application_role_cannot_write_and_an_unknown_name_is_refused(self, owner):
        """@tc TC-LGN01-005-P02"""
        app = create_engine(_url("APP"))
        with pytest.raises(DBAPIError), app.begin() as c:
            c.execute(text("INSERT INTO platform_auth_settings (name, value, updated_by) VALUES ('lock_limit', 3, 'x')"))
        platform = create_engine(_url("PLATFORM"))
        with pytest.raises(DBAPIError), platform.begin() as c:
            c.execute(text("INSERT INTO platform_auth_settings (name, value, updated_by) VALUES ('bogus', 3, 'x')"))
