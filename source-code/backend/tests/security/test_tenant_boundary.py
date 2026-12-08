"""
@file     tests/security/test_tenant_boundary.py
@module   Access control
@description
  (two tenants, every table, every role).
  In plain words: (two tenants, every table, every role). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_tenant_boundary.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-08
"""

import pytest
from sqlalchemy import Integer, String, create_engine, delete, select, update
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from libs.access import TenantScopeService
from libs.common import KIND_USER, ForbiddenException, Principal, RoleCode, TenantScope
from libs.database import TenantScopedQueryService
from migrations.rls_helper import RlsHelper

pytestmark = pytest.mark.security

TENANT_TABLES = ("admin_users", "api_keys", "idempotency_keys", "audit_log")


class _Base(DeclarativeBase):
    pass


class _AdminUser(_Base):
    __tablename__ = "admin_users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tenant_id: Mapped[str] = mapped_column(String(64))
    label: Mapped[str] = mapped_column(String(64))


class _ApiKey(_Base):
    __tablename__ = "api_keys"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tenant_id: Mapped[str] = mapped_column(String(64))
    label: Mapped[str] = mapped_column(String(64))


class _IdempotencyKey(_Base):
    __tablename__ = "idempotency_keys"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tenant_id: Mapped[str] = mapped_column(String(64))
    label: Mapped[str] = mapped_column(String(64))


RESOURCES = {"admin_users": _AdminUser, "api_keys": _ApiKey, "idempotency_keys": _IdempotencyKey}


class RecordingOp:
    """Stands in for the Alembic `op`: remembers every SQL statement a migration helper sends."""

    def __init__(self):
        self.statements = []

    def execute(self, statement):
        self.statements.append(str(statement))


@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    _Base.metadata.create_all(engine)
    with Session(engine) as s:
        for model in RESOURCES.values():
            s.add_all([model(id=1, tenant_id="tenant-a", label="a-1"), model(id=2, tenant_id="tenant-b", label="b-1")])
        s.commit()
        yield s


class TestTenantBoundary:
    """
    @class TestTenantBoundary
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-08
    In plain words: the attack tests of story 002: another tenant's record is never returned or changed.
    """

    @pytest.mark.parametrize("resource", sorted(RESOURCES))
    def test_changed_id_returns_nothing(self, resource, session):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: tenant A asks for, changes and deletes the id of tenant B's record: nothing is found and
        nothing changes.
        """
        model = RESOURCES[resource]
        query = TenantScopedQueryService()
        scope = TenantScope.for_tenant("tenant-a", "user-a")
        found = session.execute(query.apply(select(model).where(model.id == 2), model, scope)).all()
        changed = session.execute(query.apply(update(model).where(model.id == 2).values(label="x"), model, scope))
        removed = session.execute(query.apply(delete(model).where(model.id == 2), model, scope))
        assert found == [] and changed.rowcount == 0 and removed.rowcount == 0
        assert session.get(model, 2).label == "b-1"

    @pytest.mark.parametrize("resource", sorted(RESOURCES))
    def test_own_record_is_still_returned(self, resource, session):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the filter does not hide the caller's own record (the control is not a blanket refusal).
        """
        model = RESOURCES[resource]
        scope = TenantScope.for_tenant("tenant-a", "user-a")
        found = session.execute(TenantScopedQueryService().apply(select(model), model, scope)).scalars().all()
        assert [row.label for row in found] == ["a-1"]

    def test_changed_tenant_in_the_route_is_refused(self):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant user who writes another tenant id into the route is refused before any query.
        """
        principal = Principal(KIND_USER, "user-a", "tenant-a", RoleCode.TENANT_ADMIN)
        with pytest.raises(ForbiddenException):
            TenantScopeService().scope_for(principal, "tenant-b")

    @pytest.mark.parametrize("table", TENANT_TABLES)
    @pytest.mark.parametrize("role", ["fdapi_app", "fdapi_platform"])
    def test_rls_second_lock(self, table, role):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: for every tenant table the database itself keeps tenants apart (forced, so even the table
        owner path is covered), and only the audited platform role has a wider policy; the runtime role has none.
        """
        op = RecordingOp()
        RlsHelper().enable_for_table(op, table)
        sql = " ".join(op.statements).upper()
        assert f"ALTER TABLE {table.upper()} ENABLE ROW LEVEL SECURITY" in sql
        assert f"ALTER TABLE {table.upper()} FORCE ROW LEVEL SECURITY" in sql
        assert "BYPASSRLS" not in sql
        tenant_policy = next(x for x in op.statements if "tenant_isolation" in x)
        platform_policy = next(x for x in op.statements if "fdapi_platform" in x)
        if role == "fdapi_app":
            assert "current_setting('app.tenant_id', true)" in tenant_policy
            assert "fdapi_platform" not in tenant_policy and "USING (true)" not in tenant_policy
            assert "WITH CHECK" in tenant_policy
        else:
            assert "TO fdapi_platform" in platform_policy

    @pytest.mark.parametrize("table", ["x; DROP TABLE users", "Users", "", "a b", None, "t" * 64])
    def test_rls_helper_refuses_an_odd_table_name(self, table):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a table name that is not a plain lower-case name is refused before any SQL is sent.
        """
        op = RecordingOp()
        with pytest.raises(ValueError):
            RlsHelper().enable_for_table(op, table)
        assert op.statements == []

    def test_downgrade_undoes_the_upgrade(self):
        """
        @tc TC-SEC01-002-S01
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the matching downgrade drops both policies and switches the lock off again.
        """
        op = RecordingOp()
        RlsHelper().disable_for_table(op, "api_keys")
        sql = " ".join(op.statements).upper()
        assert "DROP POLICY IF EXISTS TENANT_ISOLATION" in sql and "DISABLE ROW LEVEL SECURITY" in sql
