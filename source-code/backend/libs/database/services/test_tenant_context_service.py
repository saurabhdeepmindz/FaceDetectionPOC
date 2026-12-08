"""
@file     libs/database/services/test_tenant_context_service.py
@module   Access control
@description
  unit tests of TenantContextService.
  In plain words: unit tests of TenantContextService.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/test_tenant_context_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-06
"""

import pytest

from libs.common import TenantScope
from libs.database.services.tenant_context_service import TenantContextService


class FakeSession:
    """In-memory stand-in for a database session: records every statement and its values."""

    def __init__(self):
        self.executed = []

    def execute(self, statement, params=None):
        self.executed.append((str(statement), params or {}))


class TestTenantContextService:
    """
    @class TestTenantContextService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-06
    In plain words: the tests of the service that tells the database which tenant a transaction belongs to.
    """

    def test_bind_sets_tenant_for_this_transaction_only(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the tenant is set as a value bound to the statement and only for the open transaction.
        """
        session = FakeSession()
        TenantContextService().bind(session, TenantScope.for_tenant("t-1", "u-1"))
        statement, params = session.executed[0]
        assert "app.tenant_id" in statement
        assert "true" in statement.lower()
        assert params == {"tenant_id": "t-1"}

    def test_tenant_value_is_never_in_the_statement_text(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a hostile tenant id cannot change the statement; it only travels as a bound value.
        """
        session = FakeSession()
        TenantContextService().bind(session, TenantScope.for_tenant("t-1'; DROP TABLE x;--", "u-1"))
        assert "DROP" not in session.executed[0][0]

    def test_bind_refuses_platform_wide_scope(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a platform wide scope cannot be bound as a tenant; it must use bind_platform.
        """
        session = FakeSession()
        with pytest.raises(ValueError):
            TenantContextService().bind(session, TenantScope.platform_wide("p-1"))
        assert session.executed == []

    @pytest.mark.parametrize("scope", [None, "t-1", object()])
    def test_bind_refuses_a_missing_or_wrong_scope(self, scope):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: no scope or a value that is not a TenantScope means nothing is bound and the call fails.
        """
        session = FakeSession()
        with pytest.raises(ValueError):
            TenantContextService().bind(session, scope)
        assert session.executed == []

    def test_bind_platform_switches_to_platform_role_for_this_transaction(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: platform work runs under the separate audited platform role, for one transaction only.
        """
        session = FakeSession()
        TenantContextService().bind_platform(session)
        statement, params = session.executed[0]
        assert statement.strip().upper().startswith("SET LOCAL ROLE")
        assert params == {}

    def test_bind_platform_without_session_fails(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: with no session the call fails instead of doing nothing quietly.
        """
        with pytest.raises(ValueError):
            TenantContextService().bind_platform(None)
