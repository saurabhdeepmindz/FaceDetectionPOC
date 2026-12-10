"""
@file     libs/accounts/repositories/auth_settings/contract.py
@module   Access control
@description
  The door of the platform sign-in settings store.
  In plain words: read the saved lock limit and idle minutes, or write them with the name of the person who changed them.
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
from abc import ABC, abstractmethod


class AuthSettingsRepository(ABC):
    """
    @class AuthSettingsRepository
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-03
    In plain words: `read` gives the saved values (None when nothing is saved); `write` keeps the given values.
    @dependencies none
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-03 | C-LGN01-05 | A05
    """

    @abstractmethod
    async def read(self) -> dict[str, int] | None:
        """The saved values by name, or None when none is saved."""

    @abstractmethod
    async def write(self, values: dict[str, int], actor: str = "platform") -> None:
        """Keeps each value; a name already saved is changed."""
