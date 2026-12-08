"""
@file     libs/accounts/policies/test_mfa_requirement_policy.py
@module   Session and credentials
@description
  Unit tests of the second-factor requirement.
  In plain words: both administrator roles need the second proof; the list is a setting; an unclear role never skips it.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/test_mfa_requirement_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-03
@owasp   A07 AC-SEC-PLT-42
"""
import pytest

from config.security_settings import SecuritySettings
from libs.accounts.policies.mfa_requirement_policy import MfaRequirementPolicy
from libs.common import RoleCode


def _policy(**kw):
    return MfaRequirementPolicy(SecuritySettings(environment="test", **kw))


class TestMfaRequirementPolicy:
    """
    @class TestMfaRequirementPolicy
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-03
    @owasp A07 AC-SEC-PLT-42
    In plain words: the unit tests of this piece (the security case TC-SEC01-016-S02 is in tests/security/test_mfa.py).
    """

    @pytest.mark.parametrize(("role", "required"), [
        (RoleCode.PLATFORM_SUPER_ADMIN, True), (RoleCode.TENANT_ADMIN, True),
        (RoleCode.PLATFORM_SUPPORT, False), (RoleCode.VIEWER, False),
        (10001, True), ("20001", True), (10002, False), ("20002", False),
    ])
    def test_default_list_is_the_two_administrator_roles(self, role, required):
        """
        @tc -
        @story US-SEC01-016
        """
        assert _policy().is_required(role) is required

    def test_the_list_is_a_setting(self):
        """
        @tc -
        @story US-SEC01-016
        In plain words: the owner can widen it to all four roles (open point B-10) without a code change.
        """
        policy = _policy(mfa_required_roles="10001,10002,20001,20002")
        assert all(policy.is_required(r) for r in RoleCode)
        assert _policy(mfa_required_roles="20001").is_required(RoleCode.PLATFORM_SUPER_ADMIN) is False

    @pytest.mark.parametrize("role", [None, "", "admin", 99999, -1, 1.5, "10001.0", object(), True])
    def test_an_unclear_role_never_skips_the_second_proof(self, role):
        """
        @tc -
        @story US-SEC01-016
        """
        assert _policy().is_required(role) is True
