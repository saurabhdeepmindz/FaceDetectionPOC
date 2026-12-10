"""
@file     libs/tenants/services/invitation_service.py
@module   Tenant administration
@description
  InvitationService.
  In plain words: sends the first administrator's invitation after the commit, and sends it again on request; a mail that fails ends in False, never in an error with inner detail.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/invitation_service.py
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-01
@contract C-PLT01-06
"""
import logging
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.common import TenantScope
from libs.database import UnitOfWorkService
from libs.tenants.errors.invitation_already_accepted_exception import InvitationAlreadyAcceptedException
from libs.tenants.errors.tenant_not_found_exception import TenantNotFoundException
from libs.tenants.ports.first_admin_port import FirstAdminPort

MailSender = Callable[[str, str], Awaitable[bool]]
log = logging.getLogger(__name__)


class InvitationService:
    """
    @class InvitationService
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-01
    @contract C-PLT01-06
    @owasp A05 AC-SEC-PLT-05-08
    In plain words: the link is made in its own unit of work (the older open link is cancelled), and the mail goes after that commit, so a mail failure
    leaves the new link and tells the caller `False`. `resend` refuses with ALREADY_ACCEPTED once the password is set. The address comes from the account, never from the caller.
    @dependencies UnitOfWorkService, FirstAdminPort, InvitationAlreadyAcceptedException, TenantNotFoundException
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-01 | C-PLT01-06 | A05 AC-SEC-PLT-05-08
    """

    def __init__(self, unit_of_work: UnitOfWorkService, admins_for: Callable[[Any], FirstAdminPort], send_mail: MailSender,
                 audit: Callable[[str, str, Any, dict[str, Any]], Awaitable[None]] | None = None) -> None:
        self._uow, self._admins_for, self._send, self._audit = unit_of_work, admins_for, send_mail, audit

    async def send_first_admin_invitation(self, scope: TenantScope, user_id: uuid.UUID, email: str) -> bool:
        async def issue(session: Any) -> str:
            return await self._admins_for(session).issue_invitation(user_id)

        raw = (await self._uow.run(scope, [issue]))[0]
        return await self._mail(email, raw)

    async def resend(self, scope: TenantScope, tenant_id: uuid.UUID) -> bool:
        async def issue(session: Any) -> tuple[str, str]:
            port = self._admins_for(session)
            ref = await port.find_first_admin(tenant_id)
            if ref is None:
                raise TenantNotFoundException()
            if await port.invitation_state(tenant_id, ref.user_id) == "accepted":
                raise InvitationAlreadyAcceptedException()
            return ref.email, await port.issue_invitation(ref.user_id)

        email, raw = (await self._uow.run(scope, [issue]))[0]
        return await self._mail(email, raw)

    async def new_link(self, scope: TenantScope, actor: str, tenant_id: uuid.UUID) -> str:
        """
        Makes a fresh one-time invitation link for the first administrator and returns its token without mailing it (the older open link is cancelled).
        The caller shows it once to a Super Administrator, who hands it over by another route. Refused with ALREADY_ACCEPTED once the password is set.
        The audit entry names the tenant and the actor and holds no token.
        """
        async def issue(session: Any) -> str:
            port = self._admins_for(session)
            ref = await port.find_first_admin(tenant_id)
            if ref is None:
                raise TenantNotFoundException()
            if await port.invitation_state(tenant_id, ref.user_id) == "accepted":
                raise InvitationAlreadyAcceptedException()
            return await port.issue_invitation(ref.user_id)

        raw = (await self._uow.run(scope, [issue]))[0]
        if self._audit is not None:
            await self._audit(actor, str(tenant_id), tenant_id, {"event": "invitation_link_shown"})
        return raw

    async def _mail(self, email: str, raw: str) -> bool:
        try:
            return bool(await self._send(email, raw))
        except Exception:  # noqa: BLE001
            log.warning("invitation mail raised an error; the caller is told it was not sent")
            return False
