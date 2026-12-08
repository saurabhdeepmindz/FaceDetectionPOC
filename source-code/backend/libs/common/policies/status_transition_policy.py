"""
@file     libs/common/policies/status_transition_policy.py
@module   Input handling
@description
  One place that decides whether a status change is allowed, by kind of item (tenant, key), using the table of each kind.
  In plain words: a change that is not in the table is refused with a conflict and the status stays.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/status_transition_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-01
@contract C-SEC01-01
@owasp   A04 AC-SEC-PLT-19
"""
from typing import Protocol

from libs.common.errors.conflict_exception import ConflictException


class _KindPolicy(Protocol):
    def assert_allowed(self, current: str, target: str) -> None: ...


class StatusTransitionPolicy:
    """
    @class StatusTransitionPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-01
    @contract C-SEC01-01
    @owasp A04 AC-SEC-PLT-19
    In plain words: table-driven. Each kind of item (for example "tenant", "key") registers its own policy; a kind that
    is not registered, a status that is not text, or a pair that is not in the table of the kind raises
    ConflictException, and the caller leaves the status as it was. The tables of the kinds are not copied here: the
    owner of each kind (TenantStatusPolicy, KeyStatusPolicy) keeps its own.
    @dependencies KeyStatusPolicy, TenantStatusPolicy (handed in by the composition, so libs/common keeps no import of a domain library)
    Class RTM: US-SEC01-009 | ST-SEC01-009-BE-01 | C-SEC01-01 | A04 AC-SEC-PLT-19
    """

    def __init__(self, kinds: dict[str, _KindPolicy] | None = None) -> None:
        self._kinds: dict[str, _KindPolicy] = dict(kinds or {})

    def register(self, kind: str, policy: _KindPolicy) -> None:
        """
        @method StatusTransitionPolicy.register
        @story US-SEC01-009
        Adds the policy of one kind; a kind is registered once.
        """
        if kind in self._kinds:
            raise ValueError("kind is already registered")
        self._kinds[kind] = policy

    def assert_allowed(self, kind: object, current: object, target: object) -> None:
        """
        @method StatusTransitionPolicy.assert_allowed
        @story US-SEC01-009
        Returns nothing for an allowed change; any other change raises ConflictException.
        """
        policy = self._kinds.get(kind) if isinstance(kind, str) else None
        if policy is None or not isinstance(current, str) or not isinstance(target, str):
            raise ConflictException()
        policy.assert_allowed(current, target)
