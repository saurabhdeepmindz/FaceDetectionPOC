"""
@file     libs/accounts/services/user_service.py
@module   Access control
@description
  Access control: a role change applies at once and is audited.
  In plain words: Access control: a role change applies at once and is audited. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/user_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-004, US-SEC01-014
@subtask  ST-SEC01-004-BE-01
"""

import uuid
from typing import Any

from libs.accounts.repositories.user.contract import UserRepository
from libs.audit import AuditAction
from libs.common import ForbiddenException, PermissionCode, Principal, RoleCode, TenantScope


class UserService:
    """
    @class UserService
    @story US-SEC01-004, US-SEC01-014
    @subtask ST-SEC01-004-BE-01
    @owasp A01 AC-SEC-PLT-04
    In plain words: Access control: a role change applies at once and is audited.
    @dependencies AuditService.record, RolePermissionPolicy, UnitOfWorkService.run, UserRepository.set_role
    Class RTM: US-SEC01-004, US-SEC01-014 | ST-SEC01-004-BE-01 | no contract | A01 AC-SEC-PLT-04
    """

    def __init__(self, users: UserRepository, audit: Any, role_policy: Any, unit_of_work: Any) -> None:  # role_policy: RolePermissionPolicy of libs.access, handed in
        self._users, self._audit, self._policy, self._uow = users, audit, role_policy, unit_of_work

    async def change_role(self, actor: Principal, user_id: uuid.UUID, new_role: object) -> None:
        """
        @method UserService.change_role
        @story US-SEC01-004, US-SEC01-014
        The target must be a `RoleCode`. A platform role needs `tenants.manage` (a tenant admin has not), any other
        role needs `users.manage` and a user of the actor's own tenant. Every refusal is the same 403. The role is
        saved in one unit of work, then the audit entry (old role, new role, who, whom) is written. The role is read
        on every request, so the new rights count from the user's next call.
        """
        role = _as_role(new_role)
        self._policy.require(actor.role, PermissionCode.TENANTS_MANAGE if role.is_platform() else PermissionCode.USERS_MANAGE)
        user = await self._target(actor, user_id)
        old = _role_name(user.role_code)

        async def save(_session: Any = None) -> None:
            await self._users.set_role(user_id, str(int(role)))

        await self._uow.run(_scope(actor), [save])
        await self._record(actor, AuditAction.ROLE_CHANGE, user_id, {"old_role": old, "new_role": role.name})

    async def unlock_account(self, actor: Principal, user_id: uuid.UUID) -> None:
        """
        @method UserService.unlock_account
        @story US-SEC01-004, US-SEC01-014
        Clears the failed count and the lock of a user of the actor's own tenant (needs `users.manage`); audited.
        """
        self._policy.require(actor.role, PermissionCode.USERS_MANAGE)
        await self._target(actor, user_id)

        async def reset(_session: Any = None) -> None:
            await self._users.reset_failures(user_id)

        await self._uow.run(_scope(actor), [reset])
        await self._record(actor, AuditAction.UNLOCK, user_id, {})

    async def create_user(self, actor: Principal, data: dict) -> None:
        """
        @method UserService.create_user
        @story US-SEC01-004, US-SEC01-014
        Not part of this card: user creation needs the password and invitation steps of EPIC-LGN-01 (DR-05).
        """
        raise NotImplementedError

    async def _target(self, actor: Principal, user_id: uuid.UUID) -> Any:
        """The account to change; an unknown account and another tenant's account give the same refusal."""
        user = await self._users.get(user_id)
        if user is None:
            raise ForbiddenException("user_unknown")
        if not _is_platform(actor) and (not actor.tenant_id or str(user.tenant_id) != str(actor.tenant_id)):
            raise ForbiddenException("other_tenant")
        return user

    async def _record(self, actor: Principal, action: AuditAction, user_id: uuid.UUID, details: dict) -> None:
        await self._audit.record(actor=actor.subject_id, action=action, target=str(user_id), result="success",
                                 tenant_id=_uuid(actor.tenant_id), details=details)


def _as_role(value: object) -> RoleCode:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ForbiddenException("role_not_valid")
    try:
        return RoleCode(value)
    except ValueError:
        raise ForbiddenException("role_not_valid") from None


def _role_name(value: object) -> str:
    try:
        return RoleCode(int(str(value))).name
    except ValueError:
        return "UNKNOWN"


def _is_platform(actor: Principal) -> bool:
    return actor.role is not None and RoleCode(int(actor.role)).is_platform()


def _scope(actor: Principal) -> TenantScope:
    if _is_platform(actor):
        return TenantScope.platform_wide(actor.subject_id)
    return TenantScope.for_tenant(str(actor.tenant_id or ""), actor.subject_id)


def _uuid(value: object) -> uuid.UUID | None:
    try:
        return uuid.UUID(str(value))
    except ValueError:
        return None
