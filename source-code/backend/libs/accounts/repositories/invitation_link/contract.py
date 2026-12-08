"""
@file     libs/accounts/repositories/invitation_link/contract.py
@module   Session and credentials
@description
  Contract of the invitation_links table: add, find by hash, cancel open links of a user, mark one used.
  In plain words: what the link service may ask of the store; the database code is in `database.py` only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/invitation_link/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.accounts.models.invitation_link_model import InvitationLinkModel


class InvitationLinkRepository(ABC):
    """
    @class InvitationLinkRepository
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-07
    In plain words: the contract of the invitation_links table; hashes only.
    @dependencies InvitationLinkModel
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-07 | no contract
    """

    @abstractmethod
    async def add(self, link: InvitationLinkModel) -> InvitationLinkModel:
        """Store a new link."""

    @abstractmethod
    async def get_by_hash(self, token_hash: str) -> InvitationLinkModel | None:
        """Find a link by the hash of its token."""

    @abstractmethod
    async def cancel_open(self, user_id: uuid.UUID, now: datetime) -> int:
        """Cancel every link of the user that is not used or cancelled yet; returns how many."""

    @abstractmethod
    async def mark_used(self, link_id: uuid.UUID, now: datetime) -> bool:
        """In one step: mark the link used if it is still open and not expired. False when it was not (a second use)."""
