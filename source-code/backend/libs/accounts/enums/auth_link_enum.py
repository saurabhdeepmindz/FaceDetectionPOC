"""
@file     libs/accounts/enums/auth_link_enum.py
@module   Session and credentials
@description
  AuthLinkPurpose and AuthLinkState.
  In plain words: what a link is for and where it stands; the state is worked out from the stored fields, never stored itself.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/enums/auth_link_enum.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-09
@contract C-LGN01-06
"""
from datetime import datetime
from enum import StrEnum
from typing import Any


class AuthLinkPurpose(StrEnum):
    """
    @class AuthLinkPurpose
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-09
    @contract C-LGN01-06
    In plain words: INVITATION and PASSWORD_RESET are stored today (the values `invitation` and `reset` of the invitation_links table). SECOND_FACTOR_RESET and BOTH
    are named for the reset stories; the table's check constraint takes them with that story's migration.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-09 | C-LGN01-06
    """

    INVITATION = "invitation"
    PASSWORD_RESET = "reset"
    SECOND_FACTOR_RESET = "mfa_reset"
    BOTH = "both"


class AuthLinkState(StrEnum):
    """
    @class AuthLinkState
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-09
    @contract C-LGN01-06
    In plain words: OPEN, USED, CANCELLED or EXPIRED. `of(link, now)` reads the link's own fields: used wins, then cancelled, then expired.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-09 | C-LGN01-06
    """

    OPEN = "open"
    USED = "used"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    @classmethod
    def of(cls, link: Any, now: datetime) -> "AuthLinkState":
        if link.used_at is not None:
            return cls.USED
        if link.cancelled_at is not None:
            return cls.CANCELLED
        return cls.EXPIRED if link.expires_at <= now else cls.OPEN
