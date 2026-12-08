"""
@file     libs/accounts/services/account_unlock_service.py
@module   Accounts
@description
  The named approver unlocks the person behind a reset request.
  In plain words: `unlock(approver, request_id)` checks rule L-D3 on the server, clears the failed count and the lock in one write and audits it; a person who is not locked is left alone and nothing is audited; a refusal is audited as a refused approval.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-09
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.errors.reset_request_not_found_exception import ResetRequestNotFoundException
from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.common import ForbiddenException, Principal, TenantScope


class AccountUnlockService:
    """
    @class AccountUnlockService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-09
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: `unlock` answers `{unlocked: true}` for every allowed call (repeating it changes nothing); not the named approver is 403 (audited, also when the person is of another tenant);
    an unknown request is 404. The unlock does not approve the reset and does not send anything.
    @dependencies UnitOfWorkService, ApproverRulePolicy, AuthAuditService
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-09 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, audit: Any) -> None:
        self._unit, self._bound, self._policy, self._audit = unit, bound, policy, audit

    async def unlock_user(self, approver: Principal, user_id: uuid.UUID) -> dict[str, bool]:
        """Unlocks one account by its id (from the user list); same rule, refusals and audit as `unlock`."""
        return await self._run(approver, None, user_id)

    async def unlock(self, approver: Principal, request_id: uuid.UUID) -> dict[str, bool]:
        """Unlocks the person who asked; see the class text for the refusals."""
        return await self._run(approver, request_id, None)

    async def _run(self, approver: Principal, request_id: uuid.UUID | None, user_id: uuid.UUID | None) -> dict[str, bool]:
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            asks, users = self._bound(session)
            if user_id is not None:
                person = await users.get(user_id)
                if person is None:
                    raise UserNotFoundException()
            else:
                request = await asks.get(request_id)
                person = await users.get(request.user_id) if request is not None else None
                if request is None or person is None:
                    raise ResetRequestNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                seen["refused"] = True
                raise ForbiddenException()
            if getattr(person, "locked_at", None) is not None or getattr(person, "status", None) == "locked":
                await users.reset_failures(person.id)
                seen["was_locked"] = True

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        if seen.get("was_locked"):
            await self._audit.record_unlock(approver_id, seen["target"], seen["tenant"])
        return {"unlocked": True}
