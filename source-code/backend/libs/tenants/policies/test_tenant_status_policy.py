"""
@file     libs/tenants/policies/test_tenant_status_policy.py
@module   Input handling
@description
  Tests of the tenant status table: every pair is either allowed or refused with a conflict.
  In plain words: only the allowed tenant status changes go through.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/tenants/policies/test_tenant_status_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-02
"""
import itertools

import pytest

from libs.common import ConflictException
from libs.tenants.policies.tenant_status_policy import TenantStatusPolicy

STATES = ("active", "suspended", "offboarded")
ALLOWED = {("active", "suspended"), ("suspended", "active"), ("active", "offboarded"), ("suspended", "offboarded")}


class TestTenantStatusPolicy:
    """
    @class TestTenantStatusPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-02
    In plain words: the tests of this piece (supporting, no TC id).
    """

    @pytest.mark.parametrize(("current", "target"), sorted(ALLOWED))
    def test_allowed_pair_passes(self, current, target):
        """
        @tc -
        @story US-SEC01-009
        """
        assert TenantStatusPolicy().assert_allowed(current, target) is None

    @pytest.mark.parametrize(
        ("current", "target"),
        [p for p in itertools.product(STATES, STATES) if p not in ALLOWED] + [("active", "deleted"), ("", "active"), ("ACTIVE", "suspended")],
    )
    def test_every_other_pair_is_a_conflict(self, current, target):
        """
        @tc -
        @story US-SEC01-009
        In plain words: same-state moves, anything out of offboarded and unknown names are refused.
        """
        with pytest.raises(ConflictException):
            TenantStatusPolicy().assert_allowed(current, target)

    def test_offboarded_is_final(self):
        """
        @tc -
        @story US-SEC01-009
        """
        assert not any(c == "offboarded" for c, _ in TenantStatusPolicy.TRANSITIONS)
