"""
@file     apps/control_panel/commands/create_super_admin_command.py
@module   Access control
@description
  CreateSuperAdminCommand: creates the first Platform Super Administrator from the host, with no password.
  In plain words: the account starts as invited with a random password nobody sees; the person sets their own through the one-time link.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/control_panel/commands/create_super_admin_command.py
@lld-synced v0.1
@status   built
@story    US-LGN01-014
@subtask  ST-LGN01-014-BE-01
@contract -
"""
import argparse
import re
import secrets
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from libs.accounts import (
    INVITATION,
    AccountState,
    AdminRole,
    AdminUserModel,
    AdminUserRepository,
    InvitationLinkService,
    PasswordHashService,
)
from libs.audit import AuditAction
from libs.common import ConflictException

ACTOR = "host"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63})+\Z", re.ASCII)
MAX_EMAIL = 254


class CreateSuperAdminCommand:
    """
    @class CreateSuperAdminCommand
    @story US-LGN01-014
    @subtask ST-LGN01-014-BE-01
    @owasp A05 AC-SEC-LGN-01-18
    In plain words: `run(email)` returns "created" or "exists"; no password is set by anyone or shown; the link goes only to `send_invitation`.
    @dependencies AdminUserRepository, PasswordHashService, InvitationLinkService, AuditService
    Class RTM: US-LGN01-014 | ST-LGN01-014-BE-01 | no contract | A05 AC-SEC-LGN-01-18
    """

    def __init__(self, users: AdminUserRepository, hasher: PasswordHashService, links: InvitationLinkService, audit: Any,
                 send_invitation: Callable[[str, str], Awaitable[None]]) -> None:
        self._users, self._hasher, self._links, self._audit, self._send = users, hasher, links, audit, send_invitation

    @staticmethod
    def parse_args(argv: list[str]) -> str:
        """
        @method CreateSuperAdminCommand.parse_args
        @story US-LGN01-014
        Reads only `--email`; any other option (a `--password` too) is an error. Returns the checked address.
        """
        parser = argparse.ArgumentParser(prog="create-super-admin", add_help=False, exit_on_error=False)
        parser.add_argument("--email", required=True)
        try:
            args = parser.parse_args(argv)
        except argparse.ArgumentError as error:
            raise ValueError(str(error)) from None
        return CreateSuperAdminCommand.validate_email(args.email)

    @staticmethod
    def validate_email(value: object) -> str:
        """
        @method CreateSuperAdminCommand.validate_email
        @story US-LGN01-014
        One plain address of at most 254 characters; returned in lower case. Anything else raises ValueError.
        """
        if not isinstance(value, str) or len(value) > MAX_EMAIL or EMAIL.match(value.strip()) is None:
            raise ValueError("a plain e-mail address is needed")
        return value.strip().lower()

    async def run(self, email: str) -> str:
        """
        @method CreateSuperAdminCommand.run
        @story US-LGN01-014
        Creates the account (state invited, no tenant, a random password hash that is thrown away), issues the link, hands it to the sender, audits.
        """
        address = self.validate_email(email)
        user = AdminUserModel(id=uuid.uuid4(), tenant_id=None, username=address, role_code=str(int(AdminRole.PLATFORM_SUPER_ADMIN)),
                              password_hash=self._hasher.hash(secrets.token_urlsafe(48)), status=AccountState.INVITED.value, failed_count=0)
        try:
            await self._users.create(user)
        except ConflictException:
            return "exists"
        await self._send(address, await self._links.issue(user.id, INVITATION))
        await self._audit.record(actor=ACTOR, action=AuditAction.ADMIN_ACTION, target=str(user.id), result="success",
                                 tenant_id=None, details={"via": "control_panel", "event": "super_admin_created"})
        return "created"
