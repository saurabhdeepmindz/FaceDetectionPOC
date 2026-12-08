"""
@file     libs/database/services/test_tenant_scoped_query_service.py
@module   Access control
@description
  adds the tenant filter and refuses a missing scope.
  In plain words: adds the tenant filter and refuses a missing scope. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/test_tenant_scoped_query_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-05
"""

import pytest
from sqlalchemy import Integer, String, select, update
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from libs.common import TenantScope
from libs.database.services.tenant_scoped_query_service import TenantScopedQueryService


class _Base(DeclarativeBase):
    pass


class _Site(_Base):
    __tablename__ = "sites"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tenant_id: Mapped[str] = mapped_column(String(64))
    name: Mapped[str] = mapped_column(String(64))


class _Global(_Base):
    __tablename__ = "global_things"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)


class FakeSession:
    def __init__(self):
        self.executed = []

    def execute(self, statement, params=None):
        self.executed.append((str(statement), params or {}))


def _sql(statement):
    compiled = statement.compile()
    return str(compiled), compiled.params


class TestTenantScopedQueryService:
    """
    @class TestTenantScopedQueryService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-05
    In plain words: the tests of the piece that adds the tenant filter to every query.
    """

    def test_filter_is_added_as_a_bound_value(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the statement gets tenant_id = value, and the value is bound, not written into the text.
        """
        scope = TenantScope.for_tenant("t-1", "u-1")
        text, params = _sql(TenantScopedQueryService().apply(select(_Site), _Site, scope))
        assert "sites.tenant_id =" in text
        assert "t-1" in params.values() and "t-1" not in text

    def test_filter_is_joined_with_the_existing_conditions(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a condition already on the statement stays, and the tenant filter is added with AND.
        """
        statement = select(_Site).where(_Site.id == 7)
        text, _ = _sql(TenantScopedQueryService().apply(statement, _Site, TenantScope.for_tenant("t-1", "u-1")))
        assert "sites.id =" in text and " AND sites.tenant_id =" in text

    def test_update_statements_are_filtered_too(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a changing statement gets the same filter, so another tenant's row cannot be changed.
        """
        statement = update(_Site).where(_Site.id == 7).values(name="x")
        text, _ = _sql(TenantScopedQueryService().apply(statement, _Site, TenantScope.for_tenant("t-1", "u-1")))
        assert "sites.tenant_id =" in text

    def test_hostile_tenant_text_cannot_change_the_statement(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant value full of SQL stays a value.
        """
        scope = TenantScope.for_tenant("t-1' OR '1'='1", "u-1")
        text, _ = _sql(TenantScopedQueryService().apply(select(_Site), _Site, scope))
        assert "OR" not in text

    @pytest.mark.parametrize("scope", [None, "t-1", object()])
    def test_missing_scope_is_refused(self, scope):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: no scope means no query; the statement is never handed back unfiltered.
        """
        with pytest.raises(ValueError):
            TenantScopedQueryService().apply(select(_Site), _Site, scope)

    def test_platform_wide_scope_is_refused(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the platform wide scope has no tenant, so it cannot be used to filter tenant data.
        """
        with pytest.raises(ValueError):
            TenantScopedQueryService().apply(select(_Site), _Site, TenantScope.platform_wide("p-1"))

    def test_model_without_a_tenant_column_is_refused(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a table that has no tenant column cannot be silently left unfiltered.
        """
        with pytest.raises(ValueError):
            TenantScopedQueryService().apply(select(_Global), _Global, TenantScope.for_tenant("t-1", "u-1"))

    def test_bind_sets_the_tenant_for_row_level_security(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the second lock: the session is told the tenant so the database filters as well.
        """
        session = FakeSession()
        TenantScopedQueryService().bind(session, TenantScope.for_tenant("t-1", "u-1"))
        assert "app.tenant_id" in session.executed[0][0]
        assert session.executed[0][1] == {"tenant_id": "t-1"}
