"""
@file     libs/accounts/services/set_password_service.py
@module   Session and credentials
@description
  Sets the first or a new password after the link check.
  In plain words: the flow value says who and which link; the rules are applied first and a refused password keeps the link; then the link is used and the hash stored.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/set_password_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-03
@contract C-LGN01-07
@owasp   A02 AC-SEC-LGN-01-14
"""
import uuid
from collections.abc import Callable
from typing import Any

from libs.accounts.errors.link_invalid_exception import LinkInvalidException
from libs.accounts.errors.password_rejected_exception import RULES, PasswordRejectedException
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.accounts.repositories.user.contract import UserRepository
from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.accounts.services.flow_value_service import FlowValueService
from libs.accounts.services.password_service import PasswordService
from libs.common import ClockService, InvalidRequestException, TenantScope

SET_UP_APP, SIGN_IN = "set_up_app", "sign_in"
PASSWORD_PURPOSES = ("invitation", "reset", "both")


class SetPasswordService:
    """
    @class SetPasswordService
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-03
    @contract C-LGN01-07
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: `set_password(flow_value, new_password)` needs a live flow value of a password purpose; a broken rule is PasswordRejectedException (422, the rule is named, the link stays open);
    otherwise the link is used up (not for a combined reset, whose link stays until the app is registered), the hash is stored and the answer says the next step: the app for an invitation or a
    combined reset, sign-in for a password reset. With a unit of work the link, the hash and the history are one transaction (all or nothing); without one the steps run one after the other. The password is in no reply, log or audit text.
    @dependencies FlowValueService, PasswordService, UserRepository, InvitationLinkRepository, AuthAuditService, ClockService
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-03 | C-LGN01-07 | A02 AC-SEC-LGN-01-14
    """

    def __init__(self, flow: FlowValueService, passwords: PasswordService, users: UserRepository, links: InvitationLinkRepository,
                 audit: AuthAuditService, clock: ClockService, unit_of_work: Any = None,
                 bound_for: Callable[[Any], tuple[UserRepository, InvitationLinkRepository, PasswordService]] | None = None) -> None:
        self._flow, self._passwords, self._users, self._links, self._audit, self._clock = flow, passwords, users, links, audit, clock
        self._uow, self._bound_for = unit_of_work, bound_for

    async def set_password(self, flow_value: object, new_password: str) -> dict:
        """
        @method SetPasswordService.set_password
        @story US-LGN01-008
        Steps: read the flow value; (in one unit of work) read the person, check the rules, mark the link used, store the hash; note the stage; audit.
        """
        record = self._flow.read(flow_value)
        if record is None or record["purpose"] not in PASSWORD_PURPOSES:
            raise LinkInvalidException()
        user = await self._write(record, new_password)
        await self._audit.record_password_set(user.id, user.tenant_id)
        return {"next_step": self.next_step(str(record["purpose"]), flow_value)}

    async def _write(self, record: dict, new_password: str) -> Any:
        """Reads the person, checks the rules, uses the link and stores the hash: one unit of work when there is one (the reads need the same role as the writes)."""
        if self._uow is None or self._bound_for is None:
            return await self._steps((self._users, self._links, self._passwords), record, new_password)

        async def apply(session: Any) -> Any:
            return await self._steps(self._bound_for(session), record, new_password)

        return (await self._uow.run(TenantScope.platform_wide(str(record["user"])), [apply]))[0]

    async def _steps(self, bound: tuple[Any, Any, Any], record: dict, new_password: str) -> Any:
        users, links, passwords = bound
        user = await users.get(uuid.UUID(record["user"]))
        if user is None:
            raise LinkInvalidException()
        await self._check_rules(passwords, user, new_password)
        if record["purpose"] != "both" and not await links.mark_used(uuid.UUID(record["link"]), self._clock.now_utc()):
            raise LinkInvalidException()
        await passwords.store_new_password(user, new_password)
        return user

    @staticmethod
    async def _check_rules(passwords: Any, user: object, new_password: str) -> None:
        try:
            await passwords.check_new_password(user, new_password)
        except InvalidRequestException as refused:
            rule = refused.issues[0]["rule"] if refused.issues else ""
            raise PasswordRejectedException(rule if rule in RULES else "min_length_12", refused.hint) from None

    def next_step(self, purpose: str, flow_value: object) -> str:
        """
        @method SetPasswordService.next_step
        @story US-LGN01-008
        Invitation and combined reset go on to the app (the flow value stays alive for it); a password reset ends the flow and goes to sign-in.
        """
        if purpose == "reset":
            self._flow.end(flow_value)
            return SIGN_IN
        self._flow.mark_password_set(flow_value)
        return SET_UP_APP
