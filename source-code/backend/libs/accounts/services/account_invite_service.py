"""
@file     libs/accounts/services/account_invite_service.py
@module   Accounts
@description
  An administrator invites a new account.
  In plain words: `invite(approver, username, role)` makes the account in state invited (no password anyone knows), issues the one-time link and sends it to that address in one unit of work; mail that does not go is 503 and nothing is kept.
  A tenant Administrator may invite a Tenant Viewer into their own tenant; a Platform Super Administrator may invite Platform Support or another Platform Super Administrator. Tenant Administrators are invited when the tenant is created.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN09-002, US-PLT04-002
@subtask  ST-TEN09-002-BE-01
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AccountState, AdminRole
from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.models.invitation_link_model import INVITATION
from libs.common import ForbiddenException, Principal, RoleCode, ServiceUnavailableException, TenantScope

ROLE_BY_NAME = {r.name.lower(): r for r in AdminRole}


def role_of(name: object) -> AdminRole | None:
    """The role named in a request (`tenant_viewer`, `platform_support`, ...) or None."""
    return ROLE_BY_NAME.get(name) if isinstance(name, str) else None


class AccountInviteService:
    """
    @class AccountInviteService
    @story US-TEN09-002, US-PLT04-002
    @subtask ST-TEN09-002-BE-01
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: answers `{id, username, role, status: "invited"}`; a role the caller may not invite is 403 (audited); an address already in use is 409; mail that does not go is 503 and no account is kept.
    @dependencies UnitOfWorkService, AdminUserRepository.create, InvitationLinkService, AuthAuditService
    Class RTM: US-TEN09-002, US-PLT04-002 | ST-TEN09-002-BE-01 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, bound: Callable[[Any], tuple[Any, Any]], send: Callable[[str, str], Awaitable[bool]],
                 random_hash: Callable[[], str], audit: Any) -> None:
        self._unit, self._bound, self._send, self._random_hash, self._audit = unit, bound, send, random_hash, audit

    async def invite(self, approver: Principal, username: str, role_name: object) -> dict[str, str]:
        approver_id = uuid.UUID(str(approver.subject_id))
        role, tenant = role_of(role_name), None
        if not self._may_invite(approver, role):
            await self._audit.record_approval_refused(approver_id, None, _uuid(approver.tenant_id))
            raise ForbiddenException()
        assert role is not None
        if not role.is_platform():
            tenant = uuid.UUID(str(approver.tenant_id))
        address = username.strip().lower()
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            users, links = self._bound(session)
            user = await users.create(AdminUserModel(id=uuid.uuid4(), tenant_id=tenant, username=address, password_hash=self._random_hash(),
                                                     role_code=str(int(role)), status=AccountState.INVITED.value))
            raw = await links.issue(user.id, INVITATION)
            if not await self._send(address, raw):
                raise ServiceUnavailableException()
            made["id"] = user.id

        await self._unit.run(TenantScope.platform_wide(str(approver.subject_id)), [act])
        await self._audit.record_invite(approver_id, made["id"], tenant, role.name.lower())
        return {"id": str(made["id"]), "username": address, "role": role.name.lower(), "status": AccountState.INVITED.value}

    @staticmethod
    def _may_invite(approver: Principal, role: AdminRole | None) -> bool:
        if role is None:
            return False
        try:
            mine = int(approver.role)
        except (TypeError, ValueError):
            return False
        if mine == int(RoleCode.TENANT_ADMIN):
            return role == AdminRole.TENANT_VIEWER and approver.tenant_id is not None
        if mine == int(RoleCode.PLATFORM_SUPER_ADMIN):
            return role in (AdminRole.PLATFORM_SUPER_ADMIN, AdminRole.PLATFORM_SUPPORT)
        return False


def _uuid(value: Any) -> uuid.UUID | None:
    return None if value is None else uuid.UUID(str(value))
