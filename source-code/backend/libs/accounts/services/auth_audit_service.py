"""
@file     libs/accounts/services/auth_audit_service.py
@module   Audit
@description
  AuthAuditService: writes every sign-in, lock, unlock, reset, approval, password set and registration to the audit.
  In plain words: who, what, when and result; never a password or a code; a failed sign-in is also counted for the alert.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/auth_audit_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-01
@contract -
"""
import uuid
from typing import Any

from libs.accounts.enums.auth_event_enum import AuthEvent
from libs.accounts.utils.audit_field_filter_util import AuditFieldFilter
from libs.audit import AuditAction


class AuthAuditService:
    """
    @class AuthAuditService
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-01
    @owasp A09 AC-SEC-LGN-01-16
    In plain words: one `record_*` method for each event; the event name goes in the detail; secrets are stripped first.
    @dependencies AuditWriterPort, AuditFieldFilter, MetricsService (optional)
    Class RTM: US-LGN01-006 | ST-LGN01-006-BE-01 | no contract | A09 AC-SEC-LGN-01-16
    """

    def __init__(self, writer: Any, metrics: Any = None, field_filter: AuditFieldFilter | None = None) -> None:
        self._writer, self._metrics, self._filter = writer, metrics, field_filter or AuditFieldFilter()

    async def record_sign_in(self, user_id: uuid.UUID | None, tenant_id: uuid.UUID | None, ok: bool,
                             reason: str | None = None, role_scope: str | None = None) -> None:
        """
        @method AuthAuditService.record_sign_in
        @story US-LGN01-006
        One row for a good or a failed sign-in step; a failure is also counted for the alert. `user_id` is None for an unknown name.
        """
        event = AuthEvent.SIGN_IN_OK if ok else AuthEvent.SIGN_IN_FAILED
        action = AuditAction.SIGN_IN if ok else AuditAction.REFUSAL
        await self._write(event, action, user_id, tenant_id, "ok" if ok else "refused", {"reason": reason} if reason else {})
        if not ok:
            self.count_failed_sign_ins(role_scope or "unknown")

    async def record_sign_out(self, user_id: uuid.UUID, tenant_id: uuid.UUID | None, reason: str = "user") -> None:
        """@method AuthAuditService.record_sign_out  A session ended: by the person (`user`) or by the idle limit (`idle`)."""
        await self._write(AuthEvent.SIGNED_OUT, AuditAction.SIGN_IN, user_id, tenant_id, "ok", {"reason": reason})

    async def record_lock(self, user_id: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_lock  The account was locked by the failed-attempt limit."""
        await self._write(AuthEvent.LOCKED, AuditAction.LOCK, user_id, tenant_id, "ok", {"reason": "limit"})

    async def record_unlock(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_unlock  An administrator unlocked an account."""
        await self._write(AuthEvent.UNLOCKED, AuditAction.UNLOCK, actor, tenant_id, "ok", {}, str(target))

    async def record_disable(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_disable  An administrator disabled an account (its sessions ended)."""
        await self._write(AuthEvent.DISABLED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_enable(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_enable  An administrator enabled a disabled account."""
        await self._write(AuthEvent.ENABLED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_invite(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None, role: str) -> None:
        """@method AuthAuditService.record_invite  An administrator invited a new account (never the link, never the address' secret)."""
        await self._write(AuthEvent.INVITED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {"role": role}, str(target))

    async def record_invite_resent(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_invite_resent  An administrator sent an invitation again (a new link; the old one no longer works)."""
        await self._write(AuthEvent.INVITE_RESENT, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_invite_cancelled(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_invite_cancelled  An administrator cancelled an invitation (the account that never signed in is removed)."""
        await self._write(AuthEvent.INVITE_CANCELLED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_role_change(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None, old: str, new: str) -> None:
        """@method AuthAuditService.record_role_change  An administrator changed the role of an account."""
        await self._write(AuthEvent.ROLE_CHANGED, AuditAction.ROLE_CHANGE, actor, tenant_id, "ok", {"old_role": old, "new_role": new}, str(target))

    async def record_removal(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None, role: str) -> None:
        """@method AuthAuditService.record_removal  A Super Administrator removed an account (kept, deactivated; its sessions ended)."""
        await self._write(AuthEvent.REMOVED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {"role": role}, str(target))

    async def record_mfa_reset(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_mfa_reset  An administrator reset the second factor of an account (a link to register a new one was sent; its sessions ended)."""
        await self._write(AuthEvent.MFA_RESET, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_reset_request(self, target: uuid.UUID | None, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_reset_request  A password or second-factor reset was asked for (target None when unknown)."""
        await self._write(AuthEvent.RESET_REQUESTED, AuditAction.ADMIN_ACTION, target, tenant_id, "ok", {})

    async def record_approval(self, actor: uuid.UUID, target: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_approval  A reset was approved by an administrator."""
        await self._write(AuthEvent.RESET_APPROVED, AuditAction.ADMIN_ACTION, actor, tenant_id, "ok", {}, str(target))

    async def record_approval_refused(self, actor: uuid.UUID, target: uuid.UUID | None, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_approval_refused  Someone who is not the named approver tried to approve a reset."""
        await self._write(AuthEvent.RESET_REFUSED, AuditAction.REFUSAL, actor, tenant_id, "refused", {}, str(target) if target else None)

    async def record_password_set(self, user_id: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_password_set  A new password was set (never the password itself)."""
        await self._write(AuthEvent.PASSWORD_SET, AuditAction.ADMIN_ACTION, user_id, tenant_id, "ok", {})

    async def record_registration(self, user_id: uuid.UUID, tenant_id: uuid.UUID | None) -> None:
        """@method AuthAuditService.record_registration  A second factor was registered."""
        await self._write(AuthEvent.FACTOR_REGISTERED, AuditAction.ADMIN_ACTION, user_id, tenant_id, "ok", {})

    def count_failed_sign_ins(self, role_scope: str) -> None:
        """@method AuthAuditService.count_failed_sign_ins  Adds one to the failed sign-in counter the alert rules read."""
        if self._metrics is not None:
            self._metrics.count_failed_sign_in(role_scope)

    async def _write(self, event: AuthEvent, action: AuditAction, actor: uuid.UUID | None, tenant_id: uuid.UUID | None,
                     result: str, details: dict, target: str | None = None) -> None:
        clean = self._filter.strip_secrets({"event": event.value, **details})
        await self._writer.record(str(actor) if actor else None, action, target, result, tenant_id=tenant_id, details=clean)
