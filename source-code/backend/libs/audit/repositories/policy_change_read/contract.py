"""
@file     libs/audit/repositories/policy_change_read/contract.py
@module   Audit Log Viewer
@description
  The contract of the read of policy changes: who changed which policy field, from what to what, and when.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-01
@contract C-TEN06-03
@owasp   A01 A09 AC-SEC-TEN-14-01
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PolicyChange:
    at: datetime
    by: str | None  # the username of the person, or None when the account is gone
    field: str
    old: str | None
    new: str | None


class PolicyChangeReadRepository(ABC):
    """
    @class PolicyChangeReadRepository
    @story US-TEN06-004
    @subtask ST-TEN06-004-BE-02
    In plain words: read-only; every call is for the session's tenant (row-level security is the second lock).
    @dependencies none
    Class RTM: US-TEN06-004 | ST-TEN06-004-BE-02 | C-TEN06-03 | A01 A09
    """

    @abstractmethod
    async def since(self, start: datetime, limit: int) -> list[PolicyChange]:
        """The policy changes at or after `start`, newest first, at most `limit`."""
