"""
@file     libs/accounts/services/account_status_service.py
@module   Accounts
@description
  An administrator disables or enables one account.
  In plain words: `disable(approver, user_id)` and `enable(approver, user_id)` check rule L-D3 on the server. A disabled person cannot sign in and their open console sessions end in the same unit of work;
  enabling gives back the state the person had (active, or invited when no password was ever set) with a clean failure count. Repeating a call changes nothing and is not audited twice; a refusal is audited.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-12
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.common import ClockService, ForbiddenException, Principal, TenantScope

DISABLED, ACTIVE, INVITED = "disabled", "active", "invited"


class AccountStatusService:
    """
    @class AccountStatusService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-12
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: `disable` answers `{status: "disabled"}` and `enable` answers `{status: "active"}` (or "invited"); not the named approver is 403 (audited), an unknown account is 404.
    @dependencies UnitOfWorkService, ApproverRulePolicy, AuthAuditService, UserRepository.set_status, AdminSessionRepository.end_all_for_user
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-12 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._audit, self._clock = unit, bound, policy, audit, clock

    async def disable(self, approver: Principal, user_id: uuid.UUID) -> dict[str, str]:
        """Disables the account and ends its open sessions."""
        return await self._run(approver, user_id, disable=True)

    async def enable(self, approver: Principal, user_id: uuid.UUID) -> dict[str, str]:
        """Gives a disabled account its earlier state back."""
        return await self._run(approver, user_id, disable=False)

    async def _run(self, approver: Principal, user_id: uuid.UUID, disable: bool) -> dict[str, str]:
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, sessions = self._bound(session)
            person = await users.get(user_id)
            if person is None:
                raise UserNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                seen["refused"] = True
                raise ForbiddenException()
            if disable:
                seen["status"] = DISABLED
                if person.status != DISABLED:
                    await users.set_status(person.id, DISABLED)
                    await sessions.end_all_for_user(person.id, self._clock.now_utc())
                    seen["changed"] = True
            else:
                seen["status"] = ACTIVE if getattr(person, "password_changed_at", None) is not None else INVITED
                if person.status == DISABLED:
                    await users.set_status(person.id, seen["status"])
                    await users.reset_failures(person.id)
                    seen["changed"] = True

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        if seen.get("changed"):
            if disable:
                await self._audit.record_disable(approver_id, seen["target"], seen["tenant"])
            else:
                await self._audit.record_enable(approver_id, seen["target"], seen["tenant"])
        return {"status": seen["status"]}
