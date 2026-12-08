"""
@file     apps/recognition_api/dependencies/test_tenant_dependency.py
@module   Access control
@description
  returns the  from the key.
  In plain words: returns the  from the key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/test_tenant_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-03
"""

import pytest

from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from libs.common import KIND_KEY, KIND_USER, ForbiddenException, Principal, RoleCode, UnauthorizedException


class TestTenantDependency:
    """
    @class TestTenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-03
    In plain words: the tests of the recognition API piece that takes the tenant from the key and nowhere else.
    """

    def test_scope_comes_from_the_key(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the scope carries the tenant and the key id of the verified key.
        """
        scope = TenantDependency()(Principal(KIND_KEY, "k-1", "t-1", None, frozenset({"verify"})))
        assert (scope.tenant_id, scope.actor_id, scope.is_platform) == ("t-1", "k-1", False)

    def test_no_principal_is_unauthorized(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a call that reaches here without a verified key is refused with 401.
        """
        with pytest.raises(UnauthorizedException):
            TenantDependency()(None)

    @pytest.mark.parametrize(
        "principal",
        [Principal(KIND_KEY, "k-1", None), Principal(KIND_KEY, "k-1", ""), Principal(KIND_USER, "u-1", "t-1", RoleCode.VIEWER)],
    )
    def test_key_without_tenant_or_a_console_user_is_forbidden(self, principal):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a key with no tenant, or a console user on the key API, gets no scope.
        """
        with pytest.raises(ForbiddenException):
            TenantDependency()(principal)

    def test_the_tenant_is_not_taken_from_anything_but_the_principal(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the call takes the principal only, so a tenant id in a body cannot be passed in.
        """
        with pytest.raises(TypeError):
            TenantDependency()(Principal(KIND_KEY, "k-1", "t-1"), "t-2")
