"""
@file     tests/security/restricted_actions_register.py
@module   Access control
@description
  the list of actions that some roles must be refused on a direct call (each screen epic registers its actions, B-16).
  In plain words: one list of "this route and method, refused to these roles" that the direct-call test walks through.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/restricted_actions_register.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-04
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

from libs.common import RoleCode

METHODS = frozenset({"GET", "POST", "PUT", "PATCH", "DELETE"})


@dataclass(frozen=True)
class RestrictedAction:
    """One route and method, and the roles that must be refused when they call it directly."""

    route: str
    method: str
    forbidden_roles: frozenset[RoleCode]


class RestrictedActionRegister:
    """
    @class RestrictedActionRegister
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-04
    In plain words: each screen epic registers its restricted actions here, once, with the roles that must be refused.
    @dependencies RoleCode
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-04 | no contract
    """

    def __init__(self) -> None:
        self._actions: dict[tuple[str, str], RestrictedAction] = {}

    def add(self, route: str, method: str, forbidden_roles: Iterable[RoleCode]) -> RestrictedAction:
        """
        @method RestrictedActionRegister.add
        @story US-SEC01-003
        Registers one action. A bad route or method, no roles, or a second entry for the same action is refused,
        so an entry cannot be weakened by a later one.
        """
        verb = method.upper() if isinstance(method, str) else ""
        roles = frozenset(RoleCode(r) for r in forbidden_roles)
        if not isinstance(route, str) or not route.startswith("/") or verb not in METHODS:
            raise ValueError("a route that starts with / and a known method are required")
        if not roles:
            raise ValueError("at least one forbidden role is required")
        if (verb, route) in self._actions:
            raise ValueError("this action is already registered")
        action = RestrictedAction(route, verb, roles)
        self._actions[(verb, route)] = action
        return action

    def actions(self) -> list[RestrictedAction]:
        """
        @method RestrictedActionRegister.actions
        @story US-SEC01-003
        Every registered action, in a fixed order.
        """
        return [self._actions[key] for key in sorted(self._actions)]
