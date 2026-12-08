"""
@file     libs/tenants/services/tenant_list_service.py
@module   Platform tenants
@description
  One page of the tenant list.
  In plain words: `list(scope, q, status, offset, limit)` checks the filter (status one of active, suspended, offboarded; q up to 100 plain characters; offset 0 or more) and returns the rows of that page and the count of all matches.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-04
@contract C-PLT01-01
@owasp   A03 AC-SEC-PLT-05-02
"""
from collections.abc import Callable
from typing import Any

from libs.common import InvalidRequestException, TenantScope
from libs.tenants.enums.tenant_status_enum import TenantStatus

MAX_SEARCH = 100


class TenantListService:
    """
    @class TenantListService
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-04
    @contract C-PLT01-01
    @owasp A03 AC-SEC-PLT-05-02
    In plain words: a bad filter is a 400 that names the field and nothing is read; a good one is one read in one unit of work.
    @dependencies UnitOfWorkService, TenantRepository
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-04 | C-PLT01-01 | A03 AC-SEC-PLT-05-02
    """

    def __init__(self, unit: Any, bound: Callable[[Any], Any]) -> None:
        self._unit, self._bound = unit, bound

    async def list(self, scope: TenantScope, q: object, status: object, offset: object, limit: int) -> tuple[list[Any], int]:
        """The rows from `offset` (0 is the first) and the total of all matches."""
        problems: list[tuple[str, str]] = []
        if q is not None and (not isinstance(q, str) or len(q) > MAX_SEARCH or any(ord(c) < 32 or ord(c) == 127 for c in q)):
            problems.append(("q", "invalid"))
        if status is not None and (not isinstance(status, str) or status not in {s.value for s in TenantStatus}):
            problems.append(("status", "invalid"))
        if isinstance(offset, bool) or not isinstance(offset, int) or offset < 0 or offset > 10_000_000:
            problems.append(("offset", "range"))
        if problems:
            raise InvalidRequestException(problems)
        clean = q.strip() if isinstance(q, str) and q.strip() else None
        got: list[tuple[list[Any], int]] = []

        async def read(session: Any) -> None:
            got.append(await self._bound(session).list_page(clean, status if isinstance(status, str) else None, int(offset), limit))  # type: ignore[call-overload]

        await self._unit.run(scope, [read])
        return got[0]
