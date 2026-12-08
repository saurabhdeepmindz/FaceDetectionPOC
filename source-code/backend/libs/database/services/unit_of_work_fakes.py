"""
@file     libs/database/services/unit_of_work_fakes.py
@module   Input handling
@description
  stand-ins for the unit of work tests: a session that keeps writes until commit, and FailAtStepFake.
  In plain words: lets a test make step n of an action fail and see that nothing earlier was kept.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/unit_of_work_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-03
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any, Self


class _SyncView:
    """What `run_sync` hands to a synchronous function: records the statements it executes."""

    def __init__(self, owner: FakeSession) -> None:
        self._owner = owner

    def execute(self, statement: Any, params: dict[str, Any] | None = None) -> None:
        self._owner.factory.statements.append((str(statement), params or {}))


class _Transaction:
    """`session.begin()`: commits when the block ends well, rolls back when it ends with an error."""

    def __init__(self, owner: FakeSession) -> None:
        self._owner = owner

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: object, exc: object, tb: object) -> None:
        factory = self._owner.factory
        if exc_type is None:
            factory.committed.extend(self._owner.pending)
            factory.commits += 1
        else:
            factory.rollbacks += 1
        self._owner.pending.clear()


class FakeSession:
    """In-memory AsyncSession stand-in: writes stay pending until the transaction commits."""

    def __init__(self, factory: FakeSessionFactory) -> None:
        self.factory = factory
        self.pending: list[str] = []

    async def __aenter__(self) -> Self:
        self.factory.opened += 1
        return self

    async def __aexit__(self, exc_type: object, exc: object, tb: object) -> None:
        self.factory.closed += 1

    def begin(self) -> _Transaction:
        return _Transaction(self)

    async def run_sync(self, fn: Callable[[Any], Any]) -> Any:
        return fn(_SyncView(self))

    def write(self, name: str) -> None:
        if self.factory.first_write_after_statements is None:
            self.factory.first_write_after_statements = len(self.factory.statements)
        self.pending.append(name)


class FakeSessionFactory:
    """Calling it gives a FakeSession; keeps the counts and the committed writes for the test to read."""

    def __init__(self) -> None:
        self.opened = 0
        self.closed = 0
        self.commits = 0
        self.rollbacks = 0
        self.committed: list[str] = []
        self.statements: list[tuple[str, dict[str, Any]]] = []
        self.first_write_after_statements: int | None = None

    def __call__(self) -> FakeSession:
        return FakeSession(self)


class FailAtStepFake:
    """
    @class FailAtStepFake
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    In plain words: builds the steps of a test action; `fail_at(n)` makes step n raise, to prove the rollback.
    @dependencies none
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-03 | no contract
    """

    def __init__(self) -> None:
        self._failing: int | None = None

    def fail_at(self, n: int) -> FailAtStepFake:
        """
        @method FailAtStepFake.fail_at
        @story US-SEC01-010
        The step with this number (counting from 1) will raise when it runs.
        """
        if isinstance(n, bool) or not isinstance(n, int) or n < 1:
            raise ValueError("the step number must be a whole number from 1")
        self._failing = n
        return self

    def steps(self, count: int) -> list[Callable[[FakeSession], Awaitable[str]]]:
        """
        @method FailAtStepFake.steps
        @story US-SEC01-010
        `count` steps; each writes "step-<number>" to the session and returns it, the failing one raises instead.
        """
        if self._failing is not None and self._failing > count:
            raise ValueError("the failing step is not one of the steps")
        return [self._make(number) for number in range(1, count + 1)]

    def _make(self, number: int) -> Callable[[FakeSession], Awaitable[str]]:
        async def step(session: FakeSession) -> str:
            session.write(f"step-{number}")
            if number == self._failing:
                raise RuntimeError("forced failure")
            return f"step-{number}"

        return step
