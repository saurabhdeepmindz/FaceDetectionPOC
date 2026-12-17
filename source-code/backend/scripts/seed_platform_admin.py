"""
@file     scripts/seed_platform_admin.py
@module   Operations
@description
  Makes the first platform super administrator on a fresh database.
  In plain words: `python scripts/seed_platform_admin.py you@example.org` creates the account in state invited and prints one set-up address for the operator to open once; nothing else is printed and nothing is stored in clear.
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
import asyncio
import sys
from pathlib import Path
from typing import Any

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from apps.admin_api.utils.platform_admin_seed_util import PlatformAdminSeed
from config.security_settings import SecuritySettings
from libs.accounts import (
    AdminUserDatabaseRepository,
    InvitationLinkDatabaseRepository,
    InvitationLinkService,
    PasswordHashService,
)
from libs.common import ClockService, ConflictException, SecureTokenService, TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.tenants import TenantModel  # noqa: F401  (registers the tenants table that accounts point to)

DEFAULT_CONSOLE = "http://localhost:3000"


async def seed(settings: SecuritySettings, email: str, factory: Any = None) -> str:
    """Creates the account and the invitation in one unit of work; returns the set-up address."""
    link = settings.platform_database_url
    if factory is None:
        if link is None:
            raise SystemExit("PLATFORM_DATABASE_URL is not set.")
        factory = create_session_factory(link.get_secret_value(), settings.database_ssl_mode, settings.tls_ca_file)
    clock, tokens = ClockService(), SecureTokenService()

    async def make(session: Any) -> str:
        links = InvitationLinkService(InvitationLinkDatabaseRepository(session), tokens, clock)
        return await PlatformAdminSeed(AdminUserDatabaseRepository(session), links, PasswordHashService(settings), tokens).seed(email)

    raw = (await UnitOfWorkService(factory).run(TenantScope.platform_wide("seed"), [make]))[0]
    return f"{(settings.console_base_url or DEFAULT_CONSOLE).rstrip('/')}/set-password?token={raw}"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        sys.stderr.write("usage: python scripts/seed_platform_admin.py <email>\n")
        return 2
    try:
        address = asyncio.run(seed(SecuritySettings.from_environment(), argv[1]))
    except ConflictException:
        sys.stderr.write("That address already has an account.\n")
        return 1
    sys.stdout.write("Open this address once to set the password and register the app:\n" + address + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
