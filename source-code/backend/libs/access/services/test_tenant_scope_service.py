"""
@file     libs/access/services/test_tenant_scope_service.py
@module   Access control
@description
  TenantScopeService.
  In plain words: TenantScopeService. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/test_tenant_scope_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-02
"""

import pytest

from libs.access.services.tenant_scope_service import TenantScopeService
from libs.common import KIND_KEY, KIND_USER, ForbiddenException, Principal, RoleCode


class FakeSecurityLog:
    """Collects the refusals the service reports (stands in for SecurityLogService)."""

    def __init__(self):
        self.refusals = []

    def refusal(self, request_ctx, reason):
        self.refusals.append((request_ctx, reason))


def _service():
    log = FakeSecurityLog()
    return TenantScopeService(security_log=log), log


def _user(role, tenant="t-1"):
    return Principal(KIND_USER, "u-1", tenant, role)


class TestTenantScopeService:
    """
    @class TestTenantScopeService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-02
    In plain words: the tests of the service that turns who is calling into the one tenant filter of the request.
    """

    def test_key_scope_is_the_tenant_of_the_key(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a key call is filtered to the tenant the key belongs to.
        """
        service, _ = _service()
        scope = service.scope_for(Principal(KIND_KEY, "k-1", "t-1", None, frozenset({"verify"})))
        assert (scope.tenant_id, scope.actor_id, scope.is_platform) == ("t-1", "k-1", False)

    def test_tenant_user_scope_is_the_tenant_of_the_user(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant user is filtered to their own tenant, also when the route names the same tenant.
        """
        service, _ = _service()
        assert service.scope_for(_user(RoleCode.TENANT_ADMIN)).tenant_id == "t-1"
        assert service.scope_for(_user(RoleCode.VIEWER), "t-1").tenant_id == "t-1"

    @pytest.mark.parametrize("role", [RoleCode.TENANT_ADMIN, RoleCode.VIEWER])
    def test_other_tenant_in_the_route_is_refused_and_logged(self, role):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a tenant user who puts another tenant in the route is refused and the refusal is logged.
        """
        service, log = _service()
        with pytest.raises(ForbiddenException):
            service.scope_for(_user(role), "t-2")
        assert len(log.refusals) == 1

    def test_key_with_another_tenant_in_the_route_is_refused(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a key cannot reach another tenant by naming it in the route.
        """
        service, log = _service()
        with pytest.raises(ForbiddenException):
            service.scope_for(Principal(KIND_KEY, "k-1", "t-1"), "t-2")
        assert len(log.refusals) == 1

    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT])
    def test_platform_role_on_a_tenant_route_is_refused_and_logged(self, role):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: DR-20: a platform role is refused on a tenant route and the refusal is logged.
        """
        service, log = _service()
        with pytest.raises(ForbiddenException):
            service.scope_for(_user(role, None), "t-1")
        assert len(log.refusals) == 1

    def test_platform_role_without_tenant_gets_the_platform_wide_scope(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a platform role on a platform route gets the marked platform wide scope.
        """
        service, _ = _service()
        scope = service.scope_for(_user(RoleCode.PLATFORM_SUPER_ADMIN, None))
        assert scope.is_platform is True and scope.tenant_id is None

    @pytest.mark.parametrize(
        "principal",
        [None, "u-1", Principal(KIND_USER, "u-1", "t-1", None), Principal(KIND_USER, "u-1", "t-1", 99999),
         Principal(KIND_USER, "u-1", None, RoleCode.VIEWER), Principal(KIND_KEY, "k-1", None)],
    )
    def test_unknown_caller_is_refused(self, principal):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: no principal, no role, an unknown role or no tenant means refused, never a scope.
        """
        service, _ = _service()
        with pytest.raises(ForbiddenException):
            service.scope_for(principal)

    def test_plain_role_number_is_accepted(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: a role stored as its number works the same as the role code.
        """
        service, _ = _service()
        assert service.scope_for(_user(20001)).tenant_id == "t-1"

    def test_refusal_log_carries_no_secret_or_other_tenant_value(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: the log line names the reason code and the caller tenant only.
        """
        service, log = _service()
        with pytest.raises(ForbiddenException):
            service.scope_for(_user(RoleCode.VIEWER), "t-2")
        ctx, reason = log.refusals[0]
        assert ctx == {"tenant_id": "t-1"}
        assert reason == "tenant_mismatch"

    def test_refusal_without_a_log_still_refuses(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: with no log wired, a mismatch is still refused.
        """
        with pytest.raises(ForbiddenException):
            TenantScopeService().scope_for(_user(RoleCode.VIEWER), "t-2")

    def test_a_failing_log_never_turns_a_refusal_into_an_allow(self):
        """
        @tc -
        @story US-SEC01-002
        @ac AC-SEC01-002-01
        In plain words: if writing the log line fails, the caller is still refused.
        """

        class BrokenLog:
            def refusal(self, request_ctx, reason):
                raise OSError("log store down")

        with pytest.raises(ForbiddenException):
            TenantScopeService(security_log=BrokenLog()).scope_for(_user(RoleCode.VIEWER), "t-2")
