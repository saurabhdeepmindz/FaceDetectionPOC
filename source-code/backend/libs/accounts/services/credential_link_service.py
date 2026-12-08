"""
@file     libs/accounts/services/credential_link_service.py
@module   Session and credentials
@description
  CredentialLinkService.
  In plain words: the one call the tenant flows need: a new one-time invitation link for an account.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/accounts/services/credential_link_service.py
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-04
@contract C-PLT01-06
"""
import uuid

from libs.accounts.models.invitation_link_model import INVITATION
from libs.accounts.services.invitation_link_service import InvitationLinkService


class CredentialLinkService:
    """
    @class CredentialLinkService
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-04
    @contract C-PLT01-06
    @owasp A02 AC-SEC-PLT-05-06
    In plain words: `create_invitation` cancels the open links of the account and returns the new one-time value once; only its hash is stored.
    @dependencies InvitationLinkService
    Class RTM: US-PLT01-003 | ST-PLT01-003-BE-04 | C-PLT01-06 | A02 AC-SEC-PLT-05-06
    """

    def __init__(self, links: InvitationLinkService) -> None:
        self._links = links

    async def create_invitation(self, user_id: uuid.UUID) -> str:
        return await self._links.issue(user_id, INVITATION)

    async def cancel_open(self, user_id: uuid.UUID) -> int:
        return await self._links.cancel_open(user_id)
