"""
@file     libs/audit/services/policy_change_query_service.py
@module   Audit Log Viewer
@description
  PolicyChangeQueryService: the policy changes of the tenant for the Audit Log Viewer, newest first, for the last 12 months.
  In plain words: a tenant Administrator or Viewer sees who changed which match-strictness or policy value, from what to what, and when; platform people are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-04
@contract C-TEN06-03
@owasp   A01 A09 AC-SEC-TEN-14-01
"""
import uuid
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from libs.audit.repositories.policy_change_read import PolicyChange
from libs.common import ClockService, ForbiddenException, Principal, RoleCode, TenantScope
from libs.database import UnitOfWorkService

KEEP_DAYS = 365  # decision B6: twelve months
LIMIT = 200


class PolicyChangeQueryService:
    """
    @class PolicyChangeQueryService
    @story US-TEN06-004
    @subtask ST-TEN06-004-BE-04
    @owasp A01 A09 AC-SEC-TEN-14-01
    In plain words: `list_changes` reads inside the caller's tenant only; old and new values are shown as stored (they are numbers).
    @dependencies UnitOfWorkService, PolicyChangeReadRepository, ClockService
    Class RTM: US-TEN06-004 | ST-TEN06-004-BE-04 | C-TEN06-03 | A01 A09
    """

    def __init__(self, unit: UnitOfWorkService, read: Callable[[Any], Any], clock: ClockService | None = None) -> None:
        self._unit, self._read, self._clock = unit, read, clock or ClockService()

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role not in (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER)):
            raise ForbiddenException("role_not_allowed")
        return tenant

    async def list_changes(self, actor: Principal) -> dict[str, Any]:
        tenant = self._tenant(actor)
        start = self._clock.now_utc() - timedelta(days=KEEP_DAYS)
        out: list[PolicyChange] = []

        async def act(session: Any) -> None:
            out.extend(await self._read(session).since(start, LIMIT))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return {"months": 12, "items": [{"at": c.at.isoformat(timespec="seconds"), "by": c.by, "field": c.field, "old": c.old, "new": c.new} for c in out]}
