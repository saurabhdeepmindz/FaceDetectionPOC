"""
@file     apps/admin_api/utils/first_admin_adapter_util.py
@module   Tenant administration
@description
  FirstAdminAdapter.
  In plain words: the account-side answer to FirstAdminPort: makes the invited tenant administrator and its one-time invitation; the platform administrator never sees the link, and only its hash is kept.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/utils/first_admin_adapter_util.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-07
@contract C-PLT01-02
"""
import uuid

from libs.accounts import (
    INVITATION,
    AccountState,
    AdminRole,
    AdminUserModel,
    AdminUserRepository,
    InvitationLinkService,
    PasswordHashService,
)
from libs.common import SecureTokenService
from libs.tenants import FirstAdminPort, FirstAdminRef


class FirstAdminAdapter(FirstAdminPort):
    """
    @class FirstAdminAdapter
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-07
    @contract C-PLT01-02
    @owasp A02 AC-SEC-PLT-05-06
    In plain words: the account is made in state invited with a password hash of a random value nobody sees, so no sign-in works before the
    invitation is accepted. The invitation value goes to the mail step only; the store keeps its hash.
    @dependencies AdminUserRepository, InvitationLinkService, PasswordHashService, SecureTokenService, FirstAdminPort
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-07 | C-PLT01-02 | A02 AC-SEC-PLT-05-06
    """

    def __init__(self, users: AdminUserRepository, links: InvitationLinkService, hasher: PasswordHashService, tokens: SecureTokenService) -> None:
        self._users, self._links, self._hasher, self._tokens = users, links, hasher, tokens

    async def create_first_admin(self, tenant_id: uuid.UUID, name: str, email: str) -> uuid.UUID:
        user = AdminUserModel(
            id=uuid.uuid4(), tenant_id=tenant_id, username=email.strip().lower(),
            password_hash=self._hasher.hash(self._tokens.new_token(32)),
            role_code=str(int(AdminRole.TENANT_ADMIN)), status=AccountState.INVITED.value)
        return (await self._users.create(user)).id

    async def issue_invitation(self, user_id: uuid.UUID) -> str:
        return await self._links.issue(user_id, INVITATION)

    async def cancel_open_invitations(self, user_id: uuid.UUID) -> int:
        return await self._links.cancel_open(user_id)

    async def find_first_admin(self, tenant_id: uuid.UUID) -> FirstAdminRef | None:
        user = await self._users.get_first_for_tenant(tenant_id, str(int(AdminRole.TENANT_ADMIN)))
        return FirstAdminRef(user.id, user.username) if user is not None else None

    async def invitation_state(self, tenant_id: uuid.UUID, user_id: uuid.UUID) -> str | None:
        user = await self._users.get_by_id(user_id)
        if user is None or user.tenant_id != tenant_id or int(user.role_code) != int(AdminRole.TENANT_ADMIN):
            return None
        return "pending" if user.status == AccountState.INVITED.value else "accepted"
