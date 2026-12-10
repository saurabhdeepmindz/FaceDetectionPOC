"""
@file     libs/accounts/services/user_list_service.py
@module   Accounts
@description
  The accounts the signed-in person may manage.
  In plain words: `list_for(person)` gives the accounts rule L-D3 names for this person (a tenant Administrator: the viewers of their own tenant; a Platform Super Administrator: tenant Administrators and platform users other than themselves; anyone else: none), each with its state and whether it is locked; no address, no hash.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-10
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.enums.admin_role_enum import AdminRole
from libs.common import Principal, RoleCode, TenantScope

SHOW_LIMIT = 200
SUPER, SUPPORT, TENANT_ADMIN, VIEWER = (str(int(RoleCode.PLATFORM_SUPER_ADMIN)), str(int(RoleCode.PLATFORM_SUPPORT)), str(int(RoleCode.TENANT_ADMIN)), str(int(RoleCode.VIEWER)))


class UserListService:
    """
    @class UserListService
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-10
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: the read is narrowed by role (and tenant) in the query and cut again by `ApproverRulePolicy` in code, so a person sees only the accounts they could unlock or approve. At most 200 are shown.
    @dependencies UnitOfWorkService, UserRepository, ApproverRulePolicy
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-10 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    def __init__(self, unit: Any, users: Callable[[Any], Any], policy: Any) -> None:
        self._unit, self._users, self._policy = unit, users, policy

    async def list_for(self, who: Principal) -> list[dict[str, Any]]:
        """The accounts this person may manage, with their state."""
        me = uuid.UUID(str(who.subject_id))
        found: list[dict[str, Any]] = []

        async def act(session: Any) -> None:
            repo = self._users(session)
            try:
                role = int(who.role)
            except (TypeError, ValueError):
                return
            if role == int(RoleCode.PLATFORM_SUPER_ADMIN):
                rows = await repo.list_scope([SUPER, SUPPORT, TENANT_ADMIN], None, SHOW_LIMIT + 1)
            elif role == int(RoleCode.PLATFORM_SUPPORT):
                for person in await repo.list_scope([SUPER, SUPPORT, TENANT_ADMIN], None, SHOW_LIMIT):  # View-only Support reads the list and manages nobody (the server refuses every change)
                    found.append(self._row(person))
                return
            elif role == int(RoleCode.TENANT_ADMIN) and who.tenant_id is not None:
                rows = await repo.list_scope([VIEWER], uuid.UUID(str(who.tenant_id)), SHOW_LIMIT + 1)
            else:
                return
            for person in rows:
                if not self._policy.may_manage(who.role, who.tenant_id, me, person.role_code, person.tenant_id, person.id):
                    continue
                found.append(self._row(person))
                if len(found) >= SHOW_LIMIT:
                    return

        await self._unit.run(TenantScope.platform_wide(str(who.subject_id)), [act])
        return found

    @staticmethod
    def read_only(who: Principal) -> bool:
        """True for View-only Support: the list is shown but nothing in it can be changed by this person."""
        try:
            return int(who.role) == int(RoleCode.PLATFORM_SUPPORT)
        except (TypeError, ValueError):
            return False

    @staticmethod
    def _row(person: Any) -> dict[str, Any]:
        return {"id": str(person.id), "username": person.username, "role": AdminRole(int(person.role_code)).name.lower(), "status": person.status,
                "locked": person.locked_at is not None or person.status == "locked", "tenant_id": None if person.tenant_id is None else str(person.tenant_id)}
