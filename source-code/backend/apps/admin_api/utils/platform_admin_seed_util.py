"""
@file     apps/admin_api/utils/platform_admin_seed_util.py
@module   Admin API
@description
  PlatformAdminSeed.
  In plain words: makes the first platform super administrator in state invited (a random password nobody sees) and gives back one invitation link value; the person then sets a password and registers the app like any invited administrator.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-019
@subtask  ST-LGN01-019-BE-10
@contract C-LGN01-06
@owasp   A02 AC-SEC-PLT-05-06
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
from libs.common import InvalidRequestException, SecureTokenService


class PlatformAdminSeed:
    """
    @class PlatformAdminSeed
    @story US-LGN01-019
    @subtask ST-LGN01-019-BE-10
    @contract C-LGN01-06
    @owasp A02 AC-SEC-PLT-05-06
    In plain words: `seed(email)` creates the account (no tenant, role Platform Super Administrator, state invited) and returns the invitation value for the operator to
    open once. A second account with the same address is refused (the user store raises ConflictException); the value is not stored, only its hash.
    @dependencies AdminUserRepository, InvitationLinkService, PasswordHashService, SecureTokenService
    Class RTM: US-LGN01-019 | ST-LGN01-019-BE-10 | C-LGN01-06 | A02 AC-SEC-PLT-05-06
    """

    def __init__(self, users: AdminUserRepository, links: InvitationLinkService, hasher: PasswordHashService, tokens: SecureTokenService) -> None:
        self._users, self._links, self._hasher, self._tokens = users, links, hasher, tokens

    async def seed(self, email: str) -> str:
        address = email.strip().lower() if isinstance(email, str) else ""
        if "@" not in address or len(address) > 254 or any(ch.isspace() for ch in address):
            raise InvalidRequestException([("email", "single_plain_address")])
        user = AdminUserModel(
            id=uuid.uuid4(), tenant_id=None, username=address, password_hash=self._hasher.hash(self._tokens.new_token(32)),
            role_code=str(int(AdminRole.PLATFORM_SUPER_ADMIN)), status=AccountState.INVITED.value)
        saved = await self._users.create(user)
        return await self._links.issue(saved.id, INVITATION)
