"""
@file     libs/accounts/services/account_remove_service.py
@module   Accounts
@description
  A Super Administrator removes a platform administrator.
  In plain words: `remove(approver, user_id)` checks rule L-D3 on the server, refuses the last active Super Administrator, marks the account removed (kept for the audit trail, never deleted) and ends every session of the person,
  all in one unit of work; the removal is audited. A removed account cannot sign in and every later read treats it as unknown.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-006, US-PLT04-013
@subtask  ST-PLT04-006-BE-02
@contract C-PLT04-06
@owasp   A01 AC-SEC-PLT-08-01
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.errors.last_super_admin_exception import LastSuperAdminException
from libs.accounts.errors.last_tenant_admin_exception import LastTenantAdminException
from libs.accounts.errors.user_not_found_exception import UserNotFoundException
from libs.common import ClockService, ForbiddenException, Principal, RoleCode, TenantScope

REMOVED = "removed"
PLATFORM_CODES = (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT))
REMOVABLE_CODES = (*PLATFORM_CODES, int(RoleCode.TENANT_ADMIN))  # a Viewer is removed by the tenant Administrator, not here


class AccountRemoveService:
    """
    @class AccountRemoveService
    @story US-PLT04-006, US-PLT04-013
    @subtask ST-PLT04-006-BE-02
    @contract C-PLT04-06
    @owasp A01 AC-SEC-PLT-08-01
    In plain words: `remove` answers nothing (204); not the named approver, oneself, or a tenant Viewer is 403 (audited); an unknown or already removed account is 404; the last active Super Administrator is 409 LAST_SUPER_ADMIN; the last active Administrator of a tenant is 409 LAST_TENANT_ADMIN;
    a failure part-way undoes the removal, the end of the sessions and nothing is audited.
    @dependencies UnitOfWorkService, ApproverRulePolicy, AuthAuditService, UserRepository.set_status, UserRepository.count_other_active_super_admins, AdminSessionRepository.end_all_for_user
    Class RTM: US-PLT04-006, US-PLT04-013 | ST-PLT04-006-BE-02 | C-PLT04-06 | A01 AC-SEC-PLT-08-01
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], policy: Any, audit: Any, clock: ClockService) -> None:
        self._unit, self._bound, self._policy, self._audit, self._clock = unit, bound, policy, audit, clock

    async def remove(self, approver: Principal, user_id: uuid.UUID) -> None:
        """Removes one platform account or tenant Administrator; see the class text for the refusals."""
        approver_id = uuid.UUID(str(approver.subject_id))
        seen: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, sessions = self._bound(session)
            person = await users.get(user_id)
            if person is None:
                raise UserNotFoundException()
            seen["target"], seen["tenant"] = person.id, person.tenant_id
            if not self._policy.may_manage(approver.role, approver.tenant_id, approver_id, person.role_code, person.tenant_id, person.id) or int(person.role_code) not in REMOVABLE_CODES:
                seen["refused"] = True
                raise ForbiddenException()
            if int(person.role_code) == int(RoleCode.PLATFORM_SUPER_ADMIN) and await users.count_other_active_super_admins(person.id) < 1:
                raise LastSuperAdminException()
            if int(person.role_code) == int(RoleCode.TENANT_ADMIN) and await users.count_other_active_tenant_admins(person.tenant_id, person.id) < 1:
                raise LastTenantAdminException()
            seen["role"] = AdminRole(int(person.role_code)).name.lower()
            await users.set_status(person.id, REMOVED)
            await sessions.end_all_for_user(person.id, self._clock.now_utc())

        try:
            await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        except ForbiddenException:
            if seen.get("refused"):
                await self._audit.record_approval_refused(approver_id, seen.get("target"), seen.get("tenant"))
            raise
        await self._audit.record_removal(approver_id, seen["target"], seen["tenant"], seen["role"])
