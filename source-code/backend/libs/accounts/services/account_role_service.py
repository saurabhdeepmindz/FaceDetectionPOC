"""
@file     libs/accounts/services/account_role_service.py
@module   Accounts
@description
  An administrator changes the role of one account.
  In plain words: `change(approver, user_id, role)` checks rule L-D3 on the server and keeps the person in their own side: a tenant account stays a tenant account (Tenant Administrator or Tenant Viewer)
  and a platform account stays a platform account (Super Administrator or Support). The person's sessions end in the same unit of work, so the new rights count from the next sign-in; the change is audited with the old and the new role.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN09-002, US-PLT04-005
@subtask  ST-PLT04-005-BE-01
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.accounts.services.account_invite_service import role_of
from libs.common import ClockService, ForbiddenException, Principal, TenantScope


class AccountRoleService:
    """
    @class AccountRoleService
    @story US-TEN09-002, US-PLT04-005
    @subtask ST-PLT04-005-BE-01
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: answers `{role}`; not the named approver, or a role of the other side, or an unknown role, is 403 (audited); an unknown account is 404; the same role again changes and audits nothing.
    @dependencies UnitOfWorkService, ApproverRulePolicy, AuthAuditService, UserRepository.set_role, AdminSessionRepository.end_all_for_user
    Class RTM: US-TEN09-002, US-PLT04-005 | ST-PLT04-005-BE-01 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._audit, self._clock = unit, bound, policy, audit, clock

    async def change(self, approver: Principal, user_id: uuid.UUID, role_name: object) -> dict[str, str]:
        approver_id = uuid.UUID(str(approver.subject_id))
        new = role_of(role_name)
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, sessions = self._bound(session)
            person = await users.get(user_id)
            if person is None:
                raise UserNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            old = role_of(AdminRole(int(person.role_code)).name.lower())
            if new is None or not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id) \
                    or old is None or new.is_platform() != old.is_platform():
                seen["refused"] = True
                raise ForbiddenException()
            seen["old"] = old
            if new != old:
                await users.set_role(person.id, str(int(new)))
                await sessions.end_all_for_user(person.id, self._clock.now_utc())
                seen["changed"] = True

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        assert new is not None
        if seen.get("changed"):
            await self._audit.record_role_change(approver_id, seen["target"], seen["tenant"], seen["old"].name.lower(), new.name.lower())
        return {"role": new.name.lower()}
