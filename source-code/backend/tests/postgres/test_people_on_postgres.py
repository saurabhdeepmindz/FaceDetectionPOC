"""
@file     tests/postgres/test_people_on_postgres.py
@module   Accounts
@description
  PostgreSQL tests of removing a platform administrator and of the action log.
  In plain words: a removed account is kept but invisible to every read, the last active Super Administrator is never removed (also by two removals at the same moment), and the action log reads only platform people's rows with their names.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-006, US-PLT04-007
@subtask  ST-PLT04-006-BE-04
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.accounts import (
    AccountRemoveService,
    AdminSessionDatabaseRepository,
    ApproverRulePolicy,
    LastSuperAdminException,
    LastTenantAdminException,
    UserDatabaseRepository,
)
from libs.audit import PlatformAuditReadDatabaseRepository
from libs.common import ClockService, ForbiddenException, Principal, TenantScope
from libs.database import UnitOfWorkService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
SUPER, SUPPORT = "10001", "10002"


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


class Audit:
    def __init__(self):
        self.events = []

    async def record_removal(self, actor, target, tenant, role):
        self.events.append(("removed", target, role))

    async def record_approval_refused(self, actor, target, tenant):
        self.events.append(("refused", target))


@pytest.fixture
def people():
    owner = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
    ids = {n: uuid.uuid4() for n in ("a", "b", "s")}
    with owner.begin() as c:
        # every other Super Administrator of the test database is parked as disabled for the test, so the count is the test's own
        parked = [r[0] for r in c.execute(text("SELECT id FROM admin_users WHERE role_code = :r AND status = 'active'"), {"r": SUPER})]
        for u in parked:
            c.execute(text("UPDATE admin_users SET status = 'disabled' WHERE id = :u"), {"u": str(u)})
        for n, role in (("a", SUPER), ("b", SUPER), ("s", SUPPORT)):
            c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code, status) VALUES (:i, :n, 'x', :r, 'active')"), {"i": str(ids[n]), "n": f"{n}-{MARK}@example.test", "r": role})
    yield ids
    with owner.begin() as c:
        for n in ids.values():
            c.execute(text("DELETE FROM admin_sessions WHERE user_id = :u"), {"u": str(n)})
            c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(n)})
        for u in parked:
            c.execute(text("UPDATE admin_users SET status = 'active' WHERE id = :u"), {"u": str(u)})


def service(audit):
    unit = UnitOfWorkService(create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip()))
    return AccountRemoveService(unit, lambda s: (UserDatabaseRepository(s), AdminSessionDatabaseRepository(s)), ApproverRulePolicy(), audit, ClockService())


def caller(user_id, role=10001):
    return Principal(kind="user", subject_id=str(user_id), tenant_id=None, role=role)


async def _status(user_id):
    out = []

    async def act(session):
        out.append(await UserDatabaseRepository(session).get(user_id))

    await UnitOfWorkService(create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip())).run(TenantScope.platform_wide("t"), [act])
    return out[0]


class TestRemovalOnPostgres:
    def test_a_removed_account_is_kept_but_invisible_and_cannot_be_removed_twice(self, people):
        """@tc TC-PLT04-006-P01"""
        audit = Audit()
        run(service(audit).remove(caller(people["a"]), people["s"]))
        assert run(_status(people["s"])) is None
        with create_engine(os.environ["FDAPI_PG_OWNER_URL"]).connect() as c:
            assert c.execute(text("SELECT status FROM admin_users WHERE id = :u"), {"u": str(people["s"])}).scalar_one() == "removed"
        assert audit.events == [("removed", people["s"], "platform_support")]
        with pytest.raises(Exception) as caught:
            run(service(audit).remove(caller(people["a"]), people["s"]))
        assert getattr(caught.value, "http_status", None) == 404

    def test_the_last_active_super_administrator_is_refused(self, people):
        """@tc TC-PLT04-006-P02"""
        run(service(Audit()).remove(caller(people["a"]), people["b"]))
        with pytest.raises(LastSuperAdminException):
            run(service(Audit()).remove(caller(people["b"]), people["a"]))  # b is removed in the store, but a stand-in caller has no row: a is the only active one
        assert run(_status(people["a"])) is not None

    def test_two_removals_at_the_same_moment_leave_one_active_super_administrator(self, people):
        """@tc TC-PLT04-006-P03"""
        async def both():
            audit = Audit()
            return await asyncio.gather(service(audit).remove(caller(people["a"]), people["b"]), service(audit).remove(caller(people["b"]), people["a"]), return_exceptions=True)

        results = run(both())
        assert sum(1 for r in results if r is None) == 1 and sum(1 for r in results if isinstance(r, LastSuperAdminException)) == 1
        alive = [run(_status(people[n])) for n in ("a", "b")]
        assert sum(1 for x in alive if x is not None) == 1

    def test_a_tenant_account_or_oneself_is_refused(self, people):
        """@tc TC-PLT04-006-P04"""
        with pytest.raises(ForbiddenException):
            run(service(Audit()).remove(caller(people["a"]), people["a"]))
        with pytest.raises(ForbiddenException):
            run(service(Audit()).remove(caller(people["s"], 10002), people["b"]))


class TestTenantAdministratorRemovalOnPostgres:
    def _tenant_with_admins(self, count):
        tenant = uuid.uuid4()
        admins = [uuid.uuid4() for _ in range(count)]
        with create_engine(os.environ["FDAPI_PG_OWNER_URL"]).begin() as c:
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": str(tenant)})
            for i, a in enumerate(admins):
                c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code, status, tenant_id) VALUES (:i, :n, 'x', 20001, 'active', :t)"), {"i": str(a), "n": f"ta{i}-{MARK}@example.test", "t": str(tenant)})
        return tenant, admins

    def _clean(self, tenant, admins):
        with create_engine(os.environ["FDAPI_PG_OWNER_URL"]).begin() as c:
            for a in admins:
                c.execute(text("DELETE FROM admin_sessions WHERE user_id = :u"), {"u": str(a)})
                c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(a)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tenant)})

    def test_one_of_two_is_removed_and_the_last_is_kept(self, people):
        """@tc TC-PLT04-017-P01"""
        tenant, admins = self._tenant_with_admins(2)
        try:
            run(service(Audit()).remove(caller(people["a"]), admins[0]))
            assert run(_status(admins[0])) is None
            with pytest.raises(LastTenantAdminException):
                run(service(Audit()).remove(caller(people["a"]), admins[1]))
            assert run(_status(admins[1])) is not None
        finally:
            self._clean(tenant, admins)

    def test_two_removals_at_the_same_moment_leave_one_administrator(self, people):
        """@tc TC-PLT04-017-P02"""
        tenant, admins = self._tenant_with_admins(2)
        try:
            async def both():
                audit = Audit()
                return await asyncio.gather(service(audit).remove(caller(people["a"]), admins[0]), service(audit).remove(caller(people["b"]), admins[1]), return_exceptions=True)

            results = run(both())
            assert sum(1 for r in results if r is None) == 1 and sum(1 for r in results if isinstance(r, LastTenantAdminException)) == 1
        finally:
            self._clean(tenant, admins)


class TestActionLogOnPostgres:
    def test_only_platform_people_rows_are_read_newest_first_with_names(self, people):
        """@tc TC-PLT04-007-P01"""
        owner = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
        now = datetime.now(UTC)
        rows = [(str(people["a"]), "unlocked", str(people["s"]), now - timedelta(minutes=2)), (str(people["a"]), "removed", str(people["s"]), now - timedelta(minutes=1)), ("not-a-platform-person", "unlocked", None, now)]
        with owner.begin() as c:
            for actor, event, target, at in rows:
                c.execute(text("INSERT INTO audit_log (tenant_id, actor, action, target, result, details, created_at, row_mac) VALUES (NULL, :a, 'admin_action', :t, 'ok', CAST(:d AS json), :c, :m)"),
                          {"a": actor, "t": target, "d": f'{{"event": "{event}"}}', "c": at, "m": f"{MARK}-{event}"})

        async def read():
            out = []

            async def act(session):
                out.extend(await PlatformAuditReadDatabaseRepository(session).entries(now - timedelta(hours=1), now + timedelta(hours=1), None, 50))

            await UnitOfWorkService(create_session_factory(os.environ["FDAPI_PG_PLATFORM_URL"].strip())).run(TenantScope.platform_wide("t"), [act])
            return out

        mine = [e for e in run(read()) if e.actor_name.endswith(f"-{MARK}@example.test")]
        assert [e.event for e in mine] == ["removed", "unlocked"] and mine[0].actor_name == f"a-{MARK}@example.test" and mine[0].target_name == f"s-{MARK}@example.test"
        assert all(e.actor_name != "not-a-platform-person" for e in run(read()))
        with owner.begin() as c:
            try:
                c.execute(text("DELETE FROM audit_log WHERE row_mac LIKE :m"), {"m": f"{MARK}-%"})
            except Exception:  # the log may refuse deletes even for the owner; the rows name a throw-away account
                pass
