"""
@file     libs/accounts/services/reset_approval_service.py
@module   Accounts
@description
  The named approver approves a reset and the one-time link goes to the person.
  In plain words: `approve(approver, request_id)` checks rule L-D3 on the server, marks the request approved in one step, makes the link and sends it to the address on the account, all in one unit of work; if the mail does not go the whole thing is undone and the request stays open.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-03
@contract C-LGN01-11
@owasp   A01 AC-SEC-LGN-01-10
"""
import uuid
from collections.abc import Awaitable, Callable
from datetime import timedelta
from typing import Any

from libs.accounts.enums.reset_request_enum import ResetKind
from libs.accounts.errors.already_decided_exception import AlreadyDecidedException
from libs.accounts.errors.reset_request_not_found_exception import ResetRequestNotFoundException
from libs.common import ClockService, ForbiddenException, Principal, ServiceUnavailableException, TenantScope

REQUEST_DAYS = 7


class ResetApprovalService:
    """
    @class ResetApprovalService
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-03
    @contract C-LGN01-11
    @owasp A01 AC-SEC-LGN-01-10
    In plain words: `approve` answers `{approved: true}`. A caller who is not the named approver gets 403 and the refusal is written to the audit (also when the request is of another tenant);
    a request that is not pending, or older than 7 days, is 409; an unknown request is 404; mail that does not go is 503 and nothing is kept (no link, request still open).
    @dependencies UnitOfWorkService, ApproverRulePolicy, InvitationLinkService, AuthAuditService, ClockService
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-03 | C-LGN01-11 | A01 AC-SEC-LGN-01-10
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any, Any]], policy: Any,
                 send: Callable[[Any, str, str], Awaitable[bool]], audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._send, self._audit, self._clock = unit, bound, policy, send, audit, clock

    async def approve(self, approver: Principal, request_id: uuid.UUID) -> dict[str, bool]:
        """Approves one request; see the class text for the refusals."""
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            asks, users, links = self._bound(session)
            request = await asks.get(request_id)
            person = await users.get(request.user_id) if request is not None else None
            if request is None or person is None:
                raise ResetRequestNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id):
                seen["refused"] = True
                raise ForbiddenException()
            now = self._clock.now_utc()
            if not await asks.mark_approved(request.id, approver_id, now, now - timedelta(days=REQUEST_DAYS)):
                raise AlreadyDecidedException()
            kind = ResetKind(request.kind)
            raw = await links.issue(person.id, kind.link_purpose)
            if not await self._send(person, raw, kind.value):
                raise ServiceUnavailableException()

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        await self._audit.record_approval(approver_id, seen["target"], seen["tenant"])
        return {"approved": True}
