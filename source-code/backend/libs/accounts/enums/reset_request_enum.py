"""
@file     libs/accounts/enums/reset_request_enum.py
@module   Accounts
@description
  The kinds and the states of a reset request.
  In plain words: ResetKind says what is reset (password, second factor, both) and gives the link purpose that goes with it; ResetState is pending until an approver decides, then approved, replaced by a newer request, or expired.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-06
@contract C-LGN01-10
@owasp   A01 AC-SEC-LGN-01-10
"""
from enum import StrEnum


class ResetKind(StrEnum):
    """
    @class ResetKind
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-06
    @contract C-LGN01-10
    In plain words: PASSWORD, SECOND_FACTOR or BOTH; `link_purpose` is the value the one-time link of that request carries.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-06 | C-LGN01-10
    """

    PASSWORD = "password"
    SECOND_FACTOR = "second_factor"
    BOTH = "both"

    @property
    def link_purpose(self) -> str:
        """The purpose written on the link: reset, mfa_reset or both."""
        return {"password": "reset", "second_factor": "mfa_reset", "both": "both"}[self.value]


class ResetState(StrEnum):
    """
    @class ResetState
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-06
    @contract C-LGN01-10
    In plain words: PENDING, then APPROVED (final), REPLACED (a newer request for the same person) or EXPIRED.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-06 | C-LGN01-10
    """

    PENDING = "pending"
    APPROVED = "approved"
    REPLACED = "replaced"
    EXPIRED = "expired"
