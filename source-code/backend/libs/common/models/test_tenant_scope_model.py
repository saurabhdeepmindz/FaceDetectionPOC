"""
@file     libs/common/models/test_tenant_scope_model.py
@module   Access control
@description
  unit tests of TenantScope.
  In plain words: unit tests of TenantScope.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/test_tenant_scope_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-01
"""

import dataclasses

import pytest

from libs.common.models.tenant_scope_model import TenantScope


class TestTenantScopeModel:
    """
    @class TestTenantScopeModel
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-01
    In plain words: the tests of TenantScope, the one tenant filter made once per request.
    """

    def test_for_tenant_holds_tenant_and_actor(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a scope for one tenant names that tenant and who acts, and is not platform wide.
        """
        scope = TenantScope.for_tenant("t-1", "u-1")
        assert (scope.tenant_id, scope.actor_id, scope.is_platform) == ("t-1", "u-1", False)

    def test_platform_wide_has_no_tenant(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a platform wide scope has no tenant and is marked as platform.
        """
        scope = TenantScope.platform_wide("p-1")
        assert (scope.tenant_id, scope.actor_id, scope.is_platform) == (None, "p-1", True)

    @pytest.mark.parametrize("tenant_id", [None, "", "   ", 5])
    def test_for_tenant_refuses_missing_tenant(self, tenant_id):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant scope cannot be made without a tenant, so no query runs unfiltered.
        """
        with pytest.raises(ValueError):
            TenantScope.for_tenant(tenant_id, "u-1")

    @pytest.mark.parametrize("actor_id", [None, ""])
    def test_scope_refuses_missing_actor(self, actor_id):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: every scope names who acts, so the audit entry can name them.
        """
        with pytest.raises(ValueError):
            TenantScope.for_tenant("t-1", actor_id)
        with pytest.raises(ValueError):
            TenantScope.platform_wide(actor_id)

    def test_require_same_tenant_accepts_own_tenant(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a record of the same tenant passes the check.
        """
        TenantScope.for_tenant("t-1", "u-1").require_same_tenant("t-1")

    @pytest.mark.parametrize("other", ["t-2", "T-1", "", None, "t-1 "])
    def test_require_same_tenant_refuses_other_tenant(self, other):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a record of another tenant, or no tenant at all, is refused.
        """
        with pytest.raises(PermissionError):
            TenantScope.for_tenant("t-1", "u-1").require_same_tenant(other)

    def test_platform_wide_scope_never_matches_a_tenant(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a platform wide scope does not pass a tenant record check (platform roles stay off tenant data).
        """
        with pytest.raises(PermissionError):
            TenantScope.platform_wide("p-1").require_same_tenant("t-1")

    def test_scope_cannot_be_changed_after_creation(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: no code downstream can swap the tenant of a scope.
        """
        scope = TenantScope.for_tenant("t-1", "u-1")
        with pytest.raises(dataclasses.FrozenInstanceError):
            scope.tenant_id = "t-2"  # type: ignore[misc]
