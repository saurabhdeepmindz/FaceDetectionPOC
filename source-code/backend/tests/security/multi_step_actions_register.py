"""
@file     tests/security/multi_step_actions_register.py
@module   Input handling
@description
  The register of multi-write actions: every action that makes more than one write is listed here with a way to force a failure at any one step.
  In plain words: each epic adds its multi-write actions here, and the rollback test breaks every one of them at every step.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/multi_step_actions_register.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-06
"""
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from libs.common import TenantScope
from libs.database.services.unit_of_work_fakes import FailAtStepFake

Step = Callable[[Any], Any]
Builder = Callable[[int | None], tuple[TenantScope, Sequence[Step]]]


@dataclass(frozen=True)
class MultiStepAction:
    """One registered action: its name, how many writes it makes, and a builder that gives the scope and the steps,
    with a failure forced at the given step number (None: no failure)."""

    name: str
    step_count: int
    build: Builder


def _framework_steps(count: int) -> Builder:
    def build(fail_at: int | None):
        fake = FailAtStepFake()
        if fail_at is not None:
            fake.fail_at(fail_at)
        return TenantScope.for_tenant("11111111-1111-4111-8111-111111111111", "actor-1"), fake.steps(count)
    return build


class MultiStepActionRegister:
    """
    @class MultiStepActionRegister
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-06
    In plain words: (each epic registers its multi-write actions). `add(name, step_count, build)` registers one;
    `actions()` lists them. The rollback test runs every action once with no failure and once for every step with a
    failure forced there. `default()` holds the self-check actions of the framework; offboarding, bulk enrolment and
    deletion are added by their epics, and the completeness test names any action the code base declares but the
    register does not hold.
    @dependencies FailAtStepFake, TenantScope
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-06 | no contract
    """

    def __init__(self) -> None:
        self._actions: dict[str, MultiStepAction] = {}

    def add(self, name: str, step_count: int, build: Builder) -> None:
        """
        @method MultiStepActionRegister.add
        @story US-SEC01-010
        Registers one action; a name is used once and an action has at least two writes (a single write is one statement).
        """
        if name in self._actions:
            raise ValueError("this action is already registered")
        if isinstance(step_count, bool) or not isinstance(step_count, int) or step_count < 2:
            raise ValueError("a multi-write action has at least two steps")
        self._actions[name] = MultiStepAction(name, step_count, build)

    def actions(self) -> list[MultiStepAction]:
        """All registered actions in the order they were added."""
        return list(self._actions.values())

    @classmethod
    def default(cls) -> "MultiStepActionRegister":
        """The register with the framework self-check actions (two, three and five writes)."""
        register = cls()
        for count in (2, 3, 5):
            register.add(f"framework_check_{count}_writes", count, _framework_steps(count))
        return register
