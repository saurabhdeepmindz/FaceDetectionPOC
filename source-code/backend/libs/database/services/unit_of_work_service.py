"""
@file     libs/database/services/unit_of_work_service.py
@module   Input handling
@description
  one transaction, rollback on any error;  for forced-failure tests.
  In plain words: one transaction, rollback on any error;  for forced-failure tests. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/unit_of_work_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-03
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from typing import Any

from libs.common import BaseApiException, TenantScope
from libs.database.services.tenant_context_service import TenantContextService

Step = Callable[[Any], Awaitable[Any]]


def _is_standard(exc: Exception) -> bool:
    """A deliberate refusal already carries a code and a status; anything else is hidden behind the generic error."""
    return isinstance(exc, BaseApiException) or (hasattr(exc, "code") and hasattr(exc, "http_status"))


class UnitOfWorkService:
    """
    @class UnitOfWorkService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    @owasp A04 AC-SEC-PLT-24
    In plain words: part of one transaction, rollback on any error; every earlier write of the action is undone.
    @dependencies TenantContextService.bind, FailAtStepFake (tests only)
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-03 | no contract | A04 AC-SEC-PLT-24
    """

    def __init__(self, session_factory: Callable[[], Any], context: TenantContextService | None = None) -> None:
        self._factory = session_factory
        self._context = context or TenantContextService()

    async def run(self, scope: TenantScope, steps: Sequence[Step]) -> list[Any]:
        """
        @method UnitOfWorkService.run
        @story US-SEC01-010
        Binds the tenant (or the platform role), opens one transaction and runs the steps in order. An error in any
        step rolls everything back; a deliberate refusal keeps its own code, any other error becomes the generic
        standard error with no inner text.
        """
        if not isinstance(scope, TenantScope):
            raise ValueError("a tenant scope is required")
        if isinstance(steps, str | bytes) or not isinstance(steps, Sequence) or not all(callable(s) for s in steps):
            raise TypeError("steps must be a list of callables")
        try:
            return await self._execute(scope, steps)
        except Exception as exc:
            if _is_standard(exc):
                raise
            raise BaseApiException() from exc

    async def _execute(self, scope: TenantScope, steps: Sequence[Step]) -> list[Any]:
        async with self._factory() as session, session.begin():
            await session.run_sync(lambda sync_session: self._bind(sync_session, scope))
            return [await step(session) for step in steps]

    def _bind(self, sync_session: Any, scope: TenantScope) -> None:
        if scope.is_platform:
            self._context.bind_platform(sync_session)
        else:
            self._context.bind(sync_session, scope)
