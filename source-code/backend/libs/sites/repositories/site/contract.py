"""
@file     libs/sites/repositories/site/contract.py
@module   Sites and groups
@description
  The contract of the sites table.
  In plain words: list with the number of employees of each, count, find by identifier or by name key, insert, rename, change state; every call names the tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-001-BE-02
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.sites.models.site_model import SiteModel


class SiteRepository(ABC):
    """
    @class SiteRepository
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-02
    In plain words: the contract of the sites table; the employee count of each entry is read at the time of the call.
    @dependencies SiteModel
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-02 | C-TEN04-01
    """

    @abstractmethod
    async def list_for_tenant(self, tenant_id: uuid.UUID, state: str | None, limit: int) -> list[tuple[SiteModel, int]]:
        """The entries of one tenant (all, or one state) with their employee counts, by name."""

    @abstractmethod
    async def count_for_tenant(self, tenant_id: uuid.UUID) -> int:
        """How many entries the tenant has."""

    @abstractmethod
    async def find(self, tenant_id: uuid.UUID, site_id: str) -> SiteModel | None:
        """One entry by its identifier, inside the tenant only."""

    @abstractmethod
    async def find_by_name_key(self, tenant_id: uuid.UUID, name_key: str) -> SiteModel | None:
        """The entry that already uses this name key, if any."""

    @abstractmethod
    async def insert(self, site: SiteModel) -> SiteModel:
        """Store a new entry."""

    @abstractmethod
    async def set_name(self, tenant_id: uuid.UUID, site_id: str, name: str, name_key: str, now: datetime) -> bool:
        """Change the name only; true when one row changed."""

    @abstractmethod
    async def set_state(self, tenant_id: uuid.UUID, site_id: str, state: str, now: datetime) -> bool:
        """Change the state only; true when one row changed."""
