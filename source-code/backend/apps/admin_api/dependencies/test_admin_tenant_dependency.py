"""
@file     apps/admin_api/dependencies/test_admin_tenant_dependency.py
@module   Access control
@description
  unit tests of AdminTenantDependency.
  In plain words: unit tests of AdminTenantDependency.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/test_admin_tenant_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-04
"""

import pytest

from apps.admin_api.dependencies.admin_tenant_dependency import AdminTenantDependency
from libs.common import ForbiddenException, Principal, TenantScope, UnauthorizedException


class FakeScopeService:
    """Stand-in for TenantScopeService: records the call and replies or raises as told."""

    def __init__(self, result=None, error=None):
        self.calls = []
        self._result = result
        self._error = error

    def scope_for(self, principal, route_tenant_id=None):
        self.calls.append((principal, route_tenant_id))
        if self._error:
            raise self._error
        return self._result


def _user(tenant="t-1"):
    return Principal(kind="user", subject_id="u-1", tenant_id=tenant, role=20001)


class TestAdminTenantDependency:
    """
    @class TestAdminTenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-04
    In plain words: the tests of the console guard that makes the tenant scope from the session and the route.
    """

    def test_returns_scope_from_service(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the scope handed to the route is the one the scope service made.
        """
        scope = TenantScope.for_tenant("t-1", "u-1")
        service = FakeScopeService(result=scope)
        assert AdminTenantDependency(service)(_user(), "t-1") is scope
        assert service.calls[0][1] == "t-1"

    def test_route_without_tenant_passes_none(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a route with no tenant in its path leaves the tenant to the session.
        """
        service = FakeScopeService(result=TenantScope.for_tenant("t-1", "u-1"))
        AdminTenantDependency(service)(_user(), None)
        assert service.calls[0][1] is None

    def test_missing_principal_is_unauthorized_and_service_not_called(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: no session means 401 and nothing else runs.
        """
        service = FakeScopeService(result=object())
        with pytest.raises(UnauthorizedException):
            AdminTenantDependency(service)(None, "t-1")
        assert service.calls == []

    @pytest.mark.parametrize("bad", ["", "a b", "t-1;drop", "t-1\n", "x" * 65, "../t-2"])
    def test_hostile_route_identifier_is_refused_before_service(self, bad):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant id in the path that is not a plain identifier never reaches the scope service.
        """
        service = FakeScopeService(result=object())
        with pytest.raises(ValueError):
            AdminTenantDependency(service)(_user(), bad)
        assert service.calls == []

    def test_forbidden_from_service_is_not_swallowed(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a refused tenant switch (403) comes out unchanged.
        """
        service = FakeScopeService(error=ForbiddenException())
        with pytest.raises(ForbiddenException):
            AdminTenantDependency(service)(_user(), "t-2")

    def test_unexpected_service_error_never_yields_a_scope(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: if the scope service breaks, the guard raises and no scope is returned (fail closed).
        """
        service = FakeScopeService(error=RuntimeError("boom"))
        with pytest.raises(RuntimeError):
            AdminTenantDependency(service)(_user(), "t-1")

    def test_service_returning_nothing_is_refused(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a service answer that is not a TenantScope is refused with 403.
        """
        with pytest.raises(ForbiddenException):
            AdminTenantDependency(FakeScopeService(result=None))(_user(), "t-1")
