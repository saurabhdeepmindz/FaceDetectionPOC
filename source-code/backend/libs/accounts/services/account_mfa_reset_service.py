"""
@file     libs/accounts/services/account_mfa_reset_service.py
@module   Accounts
@description
  An administrator resets the second factor of an account.
  In plain words: `reset(approver, user_id)` checks rule L-D3 on the server, ends every session of the person and sends them a one-time link to register a new second factor, all in one unit of work;
  if the mail does not go the whole thing is undone. The old factor stops working when the new one is registered through the link.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN09-005, US-TEN09-013
@subtask  ST-TEN09-005-BE-02
@contract C-TEN09-05
@owasp   A01 A07 AC-SEC-TEN-09-01
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts.enums.reset_request_enum import ResetKind
from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.common import (
    ClockService,
    ConflictException,
    ForbiddenException,
    Principal,
    ServiceUnavailableException,
    TenantScope,
)


class AccountMfaResetService:
    """
    @class AccountMfaResetService
    @story US-TEN09-005, US-TEN09-013
    @subtask ST-TEN09-005-BE-02
    @contract C-TEN09-05
    @owasp A01 A07 AC-SEC-TEN-09-01
    In plain words: `reset` answers `{sent: true}`; not the named approver is 403 (audited); an unknown account is 404; an account that has not signed in yet, or is disabled, is 409 (nothing to reset); mail that does not go is 503 and nothing is kept.
    @dependencies UnitOfWorkService, ApproverRulePolicy, AuthAuditService, InvitationLinkService.issue, AdminSessionRepository.end_all_for_user
    Class RTM: US-TEN09-005, US-TEN09-013 | ST-TEN09-005-BE-02 | C-TEN09-05 | A01 A07 AC-SEC-TEN-09-01
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any, Any]], policy: Any, send: Callable[[Any, str, str], Awaitable[bool]], audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._send, self._audit, self._clock = unit, bound, policy, send, audit, clock

    async def reset(self, approver: Principal, user_id: uuid.UUID) -> dict[str, bool]:
        """Sends the link and ends the sessions; see the class text for the refusals."""
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, sessions, links = self._bound(session)
            person = await users.get(user_id)
            if person is None:
                raise UserNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                seen["refused"] = True
                raise ForbiddenException()
            if getattr(person, "password_changed_at", None) is None or person.status in ("invited", "disabled"):
                raise ConflictException("There is no second factor to reset for this account.")
            await sessions.end_all_for_user(person.id, self._clock.now_utc())
            raw = await links.issue(person.id, ResetKind.SECOND_FACTOR.link_purpose)
            if not await self._send(person, raw, ResetKind.SECOND_FACTOR.value):
                raise ServiceUnavailableException()

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        await self._audit.record_mfa_reset(approver_id, seen["target"], seen["tenant"])
        return {"sent": True}
