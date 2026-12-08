"""
@file     libs/accounts/services/session_lifecycle_service.py
@module   Access control
@description
  SessionLifecycleService: refresh, idle end and sign-out of an administrator session.
  In plain words: a refresh value works once; an idle, signed-out, locked or offboarded session is refused on the server.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/session_lifecycle_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-02
@contract C-LGN01-04, C-LGN01-05
"""
import uuid
from collections.abc import Awaitable, Callable
from datetime import timedelta
from typing import Any

from libs.accounts.enums.admin_role_enum import AccountState
from libs.accounts.errors.idle_session_exception import IdleSessionException
from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.repositories.admin_user.contract import AdminUserRepository
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.auth_settings_service import AuthSettingsService
from libs.accounts.services.session_service import SessionService
from libs.common import ClockService, UnauthorizedException


class SessionLifecycleService:
    """
    @class SessionLifecycleService
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-02
    @contract C-LGN01-04, C-LGN01-05
    @owasp A07 AC-SEC-LGN-01-09
    In plain words: `refresh(value)` gives new values or raises; `sign_out(session)` ends it on the server.
    The idle limit is read from AuthSettingsService (default 15 minutes). `tenant_gate(tenant_id)` raises when the tenant may not be used.
    @dependencies SessionService, AdminUserRepository, AuthSettingsService, AuthAuditService, ClockService
    Class RTM: US-LGN01-004 | ST-LGN01-004-BE-02 | C-LGN01-04, C-LGN01-05 | A07 AC-SEC-LGN-01-09
    """

    def __init__(self, sessions: SessionService, users: AdminUserRepository, settings: AuthSettingsService,
                 audit: AuthAuditService, clock: ClockService,
                 tenant_gate: Callable[[uuid.UUID], Awaitable[Any]] | None = None) -> None:
        self._sessions, self._users, self._settings, self._audit = sessions, users, settings, audit
        self._clock, self._tenant_gate = clock, tenant_gate

    async def refresh(self, refresh_token: str) -> dict:
        """
        @method SessionLifecycleService.refresh
        @story US-LGN01-004
        Finds the session, checks idle time and the account, then swaps in new values (an old value used again ends the session).
        """
        row = await self._sessions.find_by_refresh(refresh_token)
        if row is None or row.revoked_at is not None:
            raise UnauthorizedException("refresh unknown or ended")
        user = await self._users.get_by_id(row.user_id)
        await self.check_idle(row, user)
        await self.check_account_valid(user)
        return await self._sessions.rotate(refresh_token)

    async def sign_out(self, session_id: uuid.UUID, user_id: uuid.UUID, tenant_id: uuid.UUID | None = None) -> None:
        """
        @method SessionLifecycleService.sign_out
        @story US-LGN01-004
        The server ends the session first and writes the audit entry; the caller then clears the cookies.
        """
        await self._sessions.revoke(session_id)
        await self._audit.record_sign_out(user_id, tenant_id, "user")

    async def check_idle(self, row: AdminSessionModel, user: object | None = None) -> None:
        """
        @method SessionLifecycleService.check_idle
        @story US-LGN01-004
        Past the idle limit since the last action the session ends and the error carries the minutes.
        """
        minutes = (await self._settings.current())["idle_minutes"]
        if self._clock.now_utc() - row.last_seen_at > timedelta(minutes=minutes):
            await self._sessions.revoke(row.id)
            await self._audit.record_sign_out(row.user_id, getattr(user, "tenant_id", None), "idle")
            raise IdleSessionException(minutes)

    async def check_account_valid(self, user: object | None) -> None:
        """
        @method SessionLifecycleService.check_account_valid
        @story US-LGN01-004
        The account must exist and be active (not locked, not still invited); a tenant that may not be used refuses through the gate.
        """
        if user is None or getattr(user, "status", None) != AccountState.ACTIVE.value:
            raise UnauthorizedException("account not usable")
        if self._tenant_gate is not None and getattr(user, "tenant_id", None) is not None:
            await self._tenant_gate(user.tenant_id)
