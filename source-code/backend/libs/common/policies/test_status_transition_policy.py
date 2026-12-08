"""
@file     libs/common/policies/test_status_transition_policy.py
@module   Input handling
@description
  Unit tests of the status transition policy.
  In plain words: only the pairs of the table pass; an unknown kind or status is a conflict; the status stays.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/test_status_transition_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-01
@owasp   A04 AC-SEC-PLT-19
"""
import pytest

from libs.api_keys.policies.key_status_policy import KeyStatusPolicy
from libs.common import ConflictException
from libs.common.policies.status_transition_policy import StatusTransitionPolicy
from libs.tenants.policies.tenant_status_policy import TenantStatusPolicy


def _policy():
    return StatusTransitionPolicy({"tenant": TenantStatusPolicy(), "key": KeyStatusPolicy()})


class TestStatusTransitionPolicy:
    """
    @class TestStatusTransitionPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-01
    @owasp A04 AC-SEC-PLT-19
    In plain words: the unit tests of this piece (the security case TC-SEC01-009-S01 is in tests/security/test_status_transitions.py).
    """

    @pytest.mark.parametrize(("kind", "current", "target"), [
        ("tenant", "active", "suspended"), ("tenant", "suspended", "active"), ("tenant", "active", "offboarded"),
        ("tenant", "suspended", "offboarded"), ("key", "active", "revoked"),
    ])
    def test_a_move_of_the_table_is_allowed(self, kind, current, target):
        """
        @tc -
        @story US-SEC01-009
        """
        assert _policy().assert_allowed(kind, current, target) is None

    @pytest.mark.parametrize(("kind", "current", "target"), [
        ("tenant", "offboarded", "active"), ("tenant", "offboarded", "suspended"), ("tenant", "active", "active"),
        ("key", "revoked", "active"), ("key", "active", "active"), ("key", "revoked", "revoked"),
        ("tenant", "active", "deleted"), ("key", "active", "suspended"),
    ])
    def test_any_other_move_is_a_conflict(self, kind, current, target):
        """
        @tc -
        @story US-SEC01-009
        """
        with pytest.raises(ConflictException):
            _policy().assert_allowed(kind, current, target)

    @pytest.mark.parametrize("kind", ["employee", "", None, 5, "Tenant", "tenant "])
    def test_an_unknown_kind_is_a_conflict(self, kind):
        """
        @tc -
        @story US-SEC01-009
        """
        with pytest.raises(ConflictException):
            _policy().assert_allowed(kind, "active", "suspended")

    @pytest.mark.parametrize(("current", "target"), [(None, "active"), ("active", None), (1, 2), (b"active", "suspended"), ("ACTIVE", "suspended")])
    def test_a_status_that_is_not_the_exact_text_is_a_conflict(self, current, target):
        """
        @tc -
        @story US-SEC01-009
        """
        with pytest.raises(ConflictException):
            _policy().assert_allowed("tenant", current, target)

    def test_a_kind_is_registered_once(self):
        """
        @tc -
        @story US-SEC01-009
        """
        policy = _policy()
        with pytest.raises(ValueError):
            policy.register("tenant", TenantStatusPolicy())
        policy.register("site", KeyStatusPolicy())
        assert policy.assert_allowed("site", "active", "revoked") is None

    def test_the_policy_holds_no_table_of_its_own(self):
        """
        @tc -
        @story US-SEC01-009
        In plain words: with no kind registered nothing is allowed, so a table cannot drift away from its owner.
        """
        with pytest.raises(ConflictException):
            StatusTransitionPolicy().assert_allowed("tenant", "active", "suspended")
