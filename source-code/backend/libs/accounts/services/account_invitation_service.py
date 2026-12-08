"""
@file     libs/accounts/services/account_invitation_service.py
@module   Accounts
@description
  An administrator sends an invitation again or cancels it.
  In plain words: `resend(approver, user_id)` gives a person who has not yet signed in a new one-time link by e-mail; the earlier link stops working at once. `cancel(approver, user_id)`
  removes an account that has never been used, with its links; it is not offered for a tenant Administrator (the tenant would be left with nobody, so that invitation can only be sent again).
  Both follow rule L-D3 and both leave nothing behind when the mail does not go.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN09-003, US-TEN09-004, US-PLT04-003
@subtask  ST-TEN09-003-BE-01
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AccountState, AdminRole
from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.accounts.models.invitation_link_model import INVITATION
from libs.common import (
    ConflictException,
    ForbiddenException,
    Principal,
    ServiceUnavailableException,
    TenantScope,
)


class AccountInvitationService:
    """
    @class AccountInvitationService
    @story US-TEN09-003, US-TEN09-004, US-PLT04-003
    @subtask ST-TEN09-003-BE-01
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: `resend` answers `{sent: true}`, `cancel` answers `{cancelled: true}`; not the named approver is 403 (audited); an unknown account is 404; a person who has already signed in
    (or, for cancel, a tenant Administrator) is 409; mail that does not go is 503 and the earlier link still works.
    @dependencies UnitOfWorkService, ApproverRulePolicy, InvitationLinkService, UserRepository.delete_invited, AuthAuditService
    Class RTM: US-TEN09-003, US-TEN09-004, US-PLT04-003 | ST-TEN09-003-BE-01 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, send: Callable[[str, str], Awaitable[bool]], audit: Any) -> None:
        self._unit, self._bound, self._policy, self._send, self._audit = unit, bound, policy, send, audit

    async def resend(self, approver: Principal, user_id: uuid.UUID) -> dict[str, bool]:
        seen = await self._run(approver, user_id, cancel=False)
        await self._audit.record_invite_resent(uuid.UUID(str(approver.subject_id)), seen["target"], seen["tenant"])
        return {"sent": True}

    async def cancel(self, approver: Principal, user_id: uuid.UUID) -> dict[str, bool]:
        seen = await self._run(approver, user_id, cancel=True)
        await self._audit.record_invite_cancelled(uuid.UUID(str(approver.subject_id)), seen["target"], seen["tenant"])
        return {"cancelled": True}

    async def _run(self, approver: Principal, user_id: uuid.UUID, cancel: bool) -> dict[str, Any]:
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, links = self._bound(session)
            person = await users.get(user_id)
            if person is None:
                raise UserNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                seen["refused"] = True
                raise ForbiddenException()
            if person.status != AccountState.INVITED.value:
                raise ConflictException("the person has already signed in")
            if cancel:
                if int(person.role_code) == int(AdminRole.TENANT_ADMIN):
                    raise ConflictException("a tenant administrator's invitation can only be sent again")
                if not await users.delete_invited(person.id):
                    raise ConflictException("the person has already signed in")
                return
            raw = await links.issue(person.id, INVITATION)
            if not await self._send(str(person.username), raw):
                raise ServiceUnavailableException()

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        return seen
