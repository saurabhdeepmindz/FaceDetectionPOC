"""
@file     libs/accounts/services/reset_list_service.py
@module   Accounts
@description
  The open reset requests an approver may decide.
  In plain words: `list_for(approver)` gives each pending request whose person rule L-D3 lets this approver decide (username, role, what is reset, when asked, when it runs out, whether the account is locked); other requests are not shown and not counted.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-08
@contract C-LGN01-11
@owasp   A01 AC-SEC-LGN-01-10
"""
import uuid
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.services.reset_approval_service import REQUEST_DAYS
from libs.common import ClockService, Principal, TenantScope

SCAN_LIMIT = 300
SHOW_LIMIT = 100


class ResetListService:
    """
    @class ResetListService
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-08
    @contract C-LGN01-11
    @owasp A01 AC-SEC-LGN-01-10
    In plain words: the list is cut by the same rule that guards the approval, so a person sees only the requests they could approve (a tenant Administrator sees the viewers of
    their own tenant; a Platform Super Administrator sees tenant Administrators and platform users other than themselves; anyone else sees an empty list). At most 100 are shown.
    @dependencies UnitOfWorkService, ApproverRulePolicy, ClockService
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-08 | C-LGN01-11 | A01 AC-SEC-LGN-01-10
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._clock = unit, bound, policy, clock

    async def list_for(self, approver: Principal) -> list[dict[str, Any]]:
        """The requests this approver may decide, newest first."""
        approver_id = uuid.UUID(str(approver.subject_id))
        found: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            asks, users = self._bound(session)
            span = timedelta(days=REQUEST_DAYS)
            for request in await asks.list_pending(self._clock.now_utc() - span, SCAN_LIMIT):
                person = await users.get(request.user_id)
                if person is None or not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                    continue
                found.append({"id": str(request.id), "username": person.username, "role": AdminRole(int(person.role_code)).name.lower(), "kind": request.kind,
                              "requested_at": request.requested_at.isoformat(), "expires_at": (request.requested_at + span).isoformat(), "locked": person.locked_at is not None or person.status == "locked"})
                if len(found) >= SHOW_LIMIT:
                    return

        await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        return found
