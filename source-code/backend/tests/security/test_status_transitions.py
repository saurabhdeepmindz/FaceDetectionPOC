"""
@file     tests/security/test_status_transitions.py
@module   Input handling
@description
  Security test of status changes: every pair of statuses of a tenant and of an API key is tried; only the allowed ones pass and a refused one leaves the status as it was.
  In plain words: try every move; only the table moves work; the status never changes on a refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_status_transitions.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-05
@owasp   A04 AC-SEC-PLT-19
"""
import itertools

import pytest

from libs.api_keys.policies.key_status_policy import KeyStatusPolicy
from libs.common import ConflictException
from libs.common.policies.status_transition_policy import StatusTransitionPolicy
from libs.tenants.policies.tenant_status_policy import TenantStatusPolicy

STATUSES = {
    "tenant": ["active", "suspended", "offboarded"],
    "key": ["active", "revoked"],
}
ALLOWED = {
    "tenant": {("active", "suspended"), ("suspended", "active"), ("active", "offboarded"), ("suspended", "offboarded")},
    "key": {("active", "revoked")},
}
STRANGE = ["", " ", "ACTIVE", "Active ", "deleted", "pending", "null", "None", "0", "active\n", "active\x00", "suspended;"]


class _Item:
    """An item with a status, standing for the tenant or key row."""

    def __init__(self, kind: str, status: str) -> None:
        self.kind, self.status = kind, status


def _change(policy: StatusTransitionPolicy, item: _Item, target: str) -> None:
    policy.assert_allowed(item.kind, item.status, target)
    item.status = target  # runs only when the policy did not refuse


def _policy() -> StatusTransitionPolicy:
    return StatusTransitionPolicy({"tenant": TenantStatusPolicy(), "key": KeyStatusPolicy()})


class TestStatusTransitions:
    """
    @class TestStatusTransitions
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-05
    @owasp A04 AC-SEC-PLT-19
    In plain words: every pair of statuses, including the ones that make no sense.
    """

    @pytest.mark.security
    def test_every_pair(self):
        """
        @tc TC-SEC01-009-S01
        @story US-SEC01-009
        @ac AC-SEC01-009-01
        In plain words: for a tenant (active, suspended, offboarded) and a key (active, revoked), every pair of current
        and requested status is tried; only the allowed ones succeed, every other is a ConflictException (409) and the
        status is unchanged afterwards.
        """
        policy = _policy()
        tried = 0
        for kind, statuses in STATUSES.items():
            for current, target in itertools.product(statuses, repeat=2):
                item = _Item(kind, current)
                if (current, target) in ALLOWED[kind]:
                    _change(policy, item, target)
                    assert item.status == target, f"{kind}: {current} -> {target} should work"
                else:
                    with pytest.raises(ConflictException) as caught:
                        _change(policy, item, target)
                    assert caught.value.http_status == 409
                    assert item.status == current, f"{kind}: {current} -> {target} changed the status"
                tried += 1
        assert tried == 9 + 4

    @pytest.mark.security
    def test_a_status_name_that_is_not_in_the_list_is_refused(self):
        """
        @tc TC-SEC01-009-S01
        @story US-SEC01-009
        @ac AC-SEC01-009-01
        """
        policy = _policy()
        for kind, statuses in STATUSES.items():
            for strange in STRANGE:
                for valid in statuses:
                    for current, target in ((valid, strange), (strange, valid)):
                        item = _Item(kind, current)
                        with pytest.raises(ConflictException):
                            _change(policy, item, target)
                        assert item.status == current

    @pytest.mark.security
    def test_an_offboarded_tenant_and_a_revoked_key_never_come_back(self):
        """
        @tc TC-SEC01-009-S01
        @story US-SEC01-009
        @ac AC-SEC01-009-01
        In plain words: the two end states have no way out, by any route of two or three steps.
        """
        policy = _policy()
        for kind, end in (("tenant", "offboarded"), ("key", "revoked")):
            reachable = {end}
            for _ in range(3):
                for status in reachable:
                    for target in STATUSES[kind] + STRANGE:
                        try:
                            policy.assert_allowed(kind, status, target)
                            reachable.add(target)
                        except ConflictException:
                            pass
            assert reachable == {end}

    @pytest.mark.security
    def test_a_request_for_the_same_status_is_a_conflict_not_a_silent_pass(self):
        """
        @tc TC-SEC01-009-S01
        @story US-SEC01-009
        @ac AC-SEC01-009-01
        """
        policy = _policy()
        for kind, statuses in STATUSES.items():
            for status in statuses:
                with pytest.raises(ConflictException):
                    policy.assert_allowed(kind, status, status)
