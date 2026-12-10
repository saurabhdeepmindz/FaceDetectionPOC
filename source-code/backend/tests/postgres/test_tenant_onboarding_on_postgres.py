"""
@file     tests/postgres/test_tenant_onboarding_on_postgres.py
@module   Platform tenants
@description
  Runs the tenant creation records and the link purposes against PostgreSQL 16 with the real roles.
  In plain words: the platform role writes a tenant, its limits and links of all four purposes; the application role sees only its own limits.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-09
"""
import asyncio
import hashlib
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from libs.accounts import InvitationLinkDatabaseRepository, InvitationLinkModel
from libs.common import ConflictException
from libs.database import create_session_factory
from libs.tenants import (
    TenantDatabaseRepository,
    TenantLimitsDatabaseRepository,
    TenantLimitsModel,
    TenantModel,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
USER = uuid.uuid4()
CREATED = []


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"]


@pytest.fixture(scope="module")
def owner():
    engine = create_engine(_url("OWNER"))
    with engine.begin() as c:
        c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code) VALUES (:i, :u, 'x', '10001')"), {"i": str(USER), "u": f"pg-{MARK}@example.test"})
    yield engine
    with engine.begin() as c:
        c.execute(text("DELETE FROM invitation_links WHERE user_id = :u"), {"u": str(USER)})
        c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(USER)})
        for tid in CREATED:
            c.execute(text("DELETE FROM tenant_limits WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


@pytest.fixture
def platform():
    return create_session_factory(_url("PLATFORM").strip())


async def _create(factory, code):
    async with factory() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await TenantLimitsDatabaseRepository(session).create(TenantLimitsModel(tenant_id=tenant.id, requests_per_minute=60, monthly_allowance=1000))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


class TestTenantOnboardingOnPostgres:
    def test_the_platform_role_writes_a_tenant_with_its_limits_and_a_display_number(self, owner, platform):
        """@tc TC-PLT01-001-P01"""
        first, second = run(_create(platform, f"PA{MARK}")), run(_create(platform, f"PB{MARK}"))
        with owner.connect() as c:
            numbers = [c.execute(text("SELECT display_no FROM tenants WHERE id = :t"), {"t": str(t)}).scalar() for t in (first, second)]
            limits = c.execute(text("SELECT requests_per_minute, monthly_allowance FROM tenant_limits WHERE tenant_id = :t"), {"t": str(first)}).one()
        assert all(isinstance(n, int) for n in numbers) and numbers[0] < numbers[1]
        assert tuple(limits) == (60, 1000)

    def test_offboarding_writes_the_time_and_the_keep_date_twelve_months_later(self, owner, platform):
        """@tc TC-PLT01-014-P01 (suggested keep period, TBD-PLT01-01)"""
        tid = run(_create(platform, f"KP{MARK}"))

        async def go():
            async with platform() as session:
                repo = TenantDatabaseRepository(session)
                ok = await repo.update_status(tid, "active", "offboarded", 12)
                await session.commit()
                return ok

        assert run(go()) is True
        with owner.connect() as c:
            row = c.execute(text("SELECT offboarded_at, usage_retain_until, usage_retain_until - offboarded_at FROM tenants WHERE id = :t"), {"t": str(tid)}).one()
        assert row[0] is not None and 360 <= row[2].days <= 366

    def test_the_keep_period_is_per_tenant_defaults_to_12_is_range_checked_and_moves_the_date(self, owner, platform):
        """@tc TC-PLT01-014-P02 (keep period per tenant)"""
        tid = run(_create(platform, f"KM{MARK}"))
        with owner.connect() as c:
            assert c.execute(text("SELECT keep_months FROM tenants WHERE id = :t"), {"t": str(tid)}).scalar() == 12

        async def go(months, offboard=False):
            async with platform() as session:
                repo = TenantDatabaseRepository(session)
                if offboard:
                    assert await repo.update_status(tid, "active", "offboarded", 24)
                ok = await repo.set_keep_months(tid, months)
                await session.commit()
                return ok

        assert run(go(36, offboard=True)) is True
        with owner.connect() as c:
            row = c.execute(text("SELECT keep_months, usage_retain_until - offboarded_at FROM tenants WHERE id = :t"), {"t": str(tid)}).one()
        assert row[0] == 36 and 1090 <= row[1].days <= 1100  # the date moved with the new period
        with pytest.raises(DBAPIError):
            with owner.begin() as c:
                c.execute(text("UPDATE tenants SET keep_months = 0 WHERE id = :t"), {"t": str(tid)})

    def test_a_short_code_in_another_letter_case_is_refused(self, owner, platform):
        """@tc TC-PLT01-001-E01"""
        run(_create(platform, f"CaSe{MARK}"))
        with pytest.raises(ConflictException):
            run(_create(platform, f"cAsE{MARK}"))

    def test_the_application_role_sees_only_its_own_limits_and_cannot_write_tenants(self, owner, platform):
        """@tc TC-PLT01-001-S01"""
        mine, other = run(_create(platform, f"RA{MARK}")), run(_create(platform, f"RB{MARK}"))
        app = create_engine(_url("APP"))
        with app.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(mine)})
            seen = {str(r[0]) for r in c.execute(text("SELECT tenant_id FROM tenant_limits"))}
        assert seen == {str(mine)} and str(other) not in seen
        with pytest.raises(DBAPIError), app.begin() as c:
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:i, 'x')"), {"i": str(uuid.uuid4())})

    def test_links_of_all_four_purposes_are_stored_and_found_by_hash(self, owner, platform):
        """@tc TC-LGN01-007-P01"""
        async def work():
            now = datetime.now(UTC)
            found = {}
            for purpose in ("invitation", "reset", "mfa_reset", "both"):
                digest = hashlib.sha256(f"{MARK}-{purpose}".encode()).hexdigest()
                async with platform() as session:
                    repo = InvitationLinkDatabaseRepository(session)
                    await repo.add(InvitationLinkModel(id=uuid.uuid4(), user_id=USER, purpose=purpose, token_hash=digest, expires_at=now + timedelta(days=7), created_at=now))
                    await session.commit()
                async with platform() as session:
                    row = await InvitationLinkDatabaseRepository(session).get_by_hash(digest)
                    found[purpose] = row.purpose if row else None
            return found
        assert run(work()) == {p: p for p in ("invitation", "reset", "mfa_reset", "both")}

    def test_a_purpose_outside_the_four_is_refused_by_the_database(self, owner):
        """@tc TC-LGN01-007-S01"""
        with pytest.raises(DBAPIError), owner.begin() as c:
            c.execute(text("INSERT INTO invitation_links (id, user_id, purpose, token_hash, expires_at) VALUES (:i, :u, 'admin', :h, now())"),
                      {"i": str(uuid.uuid4()), "u": str(USER), "h": "d" * 64})

    def test_the_application_role_may_read_the_account_tables_and_row_security_hides_the_rest(self, owner):
        """@tc TC-LGN01-007-P01"""
        with create_engine(_url("APP")).begin() as c:
            for table in ("admin_sessions", "mfa_factors", "password_history", "invitation_links"):
                c.execute(text(f"SELECT count(*) FROM {table}")).scalar()  # a missing grant would raise here
            # admin_users is tenant-scoped: with no tenant bound the platform user above stays hidden
            assert c.execute(text("SELECT count(*) FROM admin_users WHERE id = :u"), {"u": str(USER)}).scalar() == 0
