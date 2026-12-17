"""
@file     scripts/unlock_super_admin.py
@module   Operations
@description
  Unlocks a locked Platform Super Administrator from the host.
  In plain words: `python scripts/unlock_super_admin.py <username>` clears the lock of a super administrator and writes one audit entry; it is the way back when the only super administrator is locked (no one else may unlock a super administrator in the console of that case). Any other role is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-09
@contract C-LGN01-03
@owasp   A01 A07 AC-SEC-LGN-01-03
"""
import asyncio
import sys
from pathlib import Path
from typing import Any

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from config.security_settings import SecuritySettings
from libs.accounts import AuthAuditService, HostUnlockService, UserDatabaseRepository
from libs.audit import AuditChainService, SessionAuditWriter
from libs.common import ClockService, TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.tenants import TenantModel  # noqa: F401  (registers the tenants table that accounts point to)


async def unlock(settings: SecuritySettings, username: str, factory: Any = None) -> bool:
    """Unlocks one super administrator in one unit of work; True when someone was unlocked."""
    link = settings.platform_database_url
    if factory is None:
        if link is None:
            raise SystemExit("PLATFORM_DATABASE_URL is not set.")
        factory = create_session_factory(link.get_secret_value(), settings.database_ssl_mode, settings.tls_ca_file)
    audit = AuthAuditService(SessionAuditWriter(factory, AuditChainService(settings), ClockService()))
    done: list[bool] = []

    async def act(session: Any) -> None:
        done.append(await HostUnlockService(UserDatabaseRepository(session), audit).unlock_super_admin(username))

    await UnitOfWorkService(factory).run(TenantScope.platform_wide("host"), [act])
    return bool(done and done[0])


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        sys.stderr.write("usage: python scripts/unlock_super_admin.py <username>\n")
        return 2
    if not asyncio.run(unlock(SecuritySettings.from_environment(), argv[1])):
        sys.stderr.write("Nothing was unlocked (no such super administrator, or the account is not locked).\n")
        return 1
    sys.stdout.write("The account is unlocked.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
