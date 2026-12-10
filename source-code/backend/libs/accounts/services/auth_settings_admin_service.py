"""
@file     libs/accounts/services/auth_settings_admin_service.py
@module   Access control
@description
  AuthSettingsAdminService: the platform owner reads and changes the lock limit and the idle minutes.
  In plain words: a Super Administrator may change the two values, a Support person may only read them; a tenant person is refused. A change is checked against its range, kept, and written to the audit log with the old and the new value.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-04
@contract C-LGN01-05
@owasp   A01 A05 A07
"""
from typing import Any

from libs.accounts.services.auth_settings_service import DEFAULTS, RANGES, AuthSettingsService
from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode

LABELS = {"lock_limit": "Wrong tries before an account is locked", "idle_minutes": "Idle minutes before a session ends"}


class AuthSettingsAdminService:
    """
    @class AuthSettingsAdminService
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-04
    @contract C-LGN01-05
    @owasp A01 A05 A07
    In plain words: `read` shows each setting with its range and default; `change` takes the names and numbers to change and answers the same view.
    @dependencies AuthSettingsService
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-04 | C-LGN01-05 | A01 A05 A07
    """

    def __init__(self, settings: AuthSettingsService) -> None:
        self._settings = settings

    @staticmethod
    def _role(actor: Principal, writer: bool) -> bool:
        try:
            role = int(actor.role)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        allowed = (int(RoleCode.PLATFORM_SUPER_ADMIN),) if writer else (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT))
        if role not in allowed:
            raise ForbiddenException("role_not_allowed")
        return role != int(RoleCode.PLATFORM_SUPER_ADMIN)

    async def _view(self, read_only: bool, changed: dict[str, Any] | None = None) -> dict[str, Any]:
        now = await self._settings.current()
        items = [{"name": n, "label": LABELS[n], "value": now[n], "default": DEFAULTS[n], "min": RANGES[n][0], "max": RANGES[n][1]} for n in DEFAULTS]
        return {"items": items, "read_only": read_only, "changed": sorted(changed or {})}

    async def read(self, actor: Principal) -> dict[str, Any]:
        return await self._view(self._role(actor, writer=False))

    async def change(self, actor: Principal, body: dict[str, Any]) -> dict[str, Any]:
        self._role(actor, writer=True)
        if not body:
            raise InvalidRequestException([("settings", "required")])
        changed = await self._settings.record_if_changed(str(actor.subject_id), body)
        return await self._view(False, changed)
