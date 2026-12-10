"""
@file     libs/accounts/repositories/auth_settings/database.py
@module   Access control
@description
  The PostgreSQL store of the platform sign-in settings.
  In plain words: one row for each setting; a write changes the row or adds it.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-03
@contract C-LGN01-05
@owasp   A05 A07
"""
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.accounts.repositories.auth_settings.contract import AuthSettingsRepository

READ = text("SELECT name, value FROM platform_auth_settings")
CHANGE = text("UPDATE platform_auth_settings SET value = :v, updated_by = :by, updated_at = now() WHERE name = :n")
ADD = text("INSERT INTO platform_auth_settings (name, value, updated_by) VALUES (:n, :v, :by)")


class AuthSettingsDatabaseRepository(AuthSettingsRepository):
    """
    @class AuthSettingsDatabaseRepository
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-03
    In plain words: the statements above; a name that is not a known setting is refused by the table.
    @dependencies AsyncSession
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-03 | C-LGN01-05 | A05
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def read(self) -> dict[str, int] | None:
        rows = (await self._session.execute(READ)).all()
        return {str(r[0]): int(r[1]) for r in rows} or None

    async def write(self, values: dict[str, int], actor: str = "platform") -> None:
        for name, value in values.items():
            if not (await self._session.execute(CHANGE, {"n": name, "v": value, "by": actor})).rowcount:
                await self._session.execute(ADD, {"n": name, "v": value, "by": actor})
