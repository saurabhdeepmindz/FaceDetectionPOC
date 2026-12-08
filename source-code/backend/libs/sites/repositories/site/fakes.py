"""
@file     libs/sites/repositories/site/fakes.py
@module   Sites and groups
@description
  An in-memory sites store for the tests.
  In plain words: same behaviour as the PostgreSQL one, with the employee counts set by the test.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-02
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import uuid
from datetime import datetime

from libs.common import ConflictException
from libs.sites.models.site_model import SiteModel
from libs.sites.repositories.site.contract import SiteRepository


class MemorySiteRepository(SiteRepository):
    """
    @class MemorySiteRepository
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-02
    In plain words: rows in a dict; `counts` maps a site id to its employee count.
    @dependencies SiteRepository
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-02 | C-TEN04-01
    """

    def __init__(self) -> None:
        self.rows: dict[tuple[uuid.UUID, str], SiteModel] = {}
        self.counts: dict[str, int] = {}

    async def list_for_tenant(self, tenant_id: uuid.UUID, state: str | None, limit: int) -> list[tuple[SiteModel, int]]:
        mine = sorted((r for (t, _), r in self.rows.items() if t == tenant_id and (state is None or r.state == state)), key=lambda r: (r.name_key, r.site_id))
        return [(r, self.counts.get(r.site_id, 0)) for r in mine[:limit]]

    async def count_for_tenant(self, tenant_id: uuid.UUID) -> int:
        return sum(1 for (t, _) in self.rows if t == tenant_id)

    async def find(self, tenant_id: uuid.UUID, site_id: str) -> SiteModel | None:
        return self.rows.get((tenant_id, site_id))

    async def find_by_name_key(self, tenant_id: uuid.UUID, name_key: str) -> SiteModel | None:
        return next((r for (t, _), r in self.rows.items() if t == tenant_id and r.name_key == name_key), None)

    async def insert(self, site: SiteModel) -> SiteModel:
        if await self.find_by_name_key(site.tenant_id, site.name_key) is not None:
            raise ConflictException("duplicate_name")
        self.rows[(site.tenant_id, site.site_id)] = site
        return site

    async def set_name(self, tenant_id: uuid.UUID, site_id: str, name: str, name_key: str, now: datetime) -> bool:
        row = self.rows.get((tenant_id, site_id))
        other = await self.find_by_name_key(tenant_id, name_key)
        if other is not None and other.site_id != site_id:
            raise ConflictException("duplicate_name")
        if row is None:
            return False
        row.name, row.name_key = name, name_key
        return True

    async def set_state(self, tenant_id: uuid.UUID, site_id: str, state: str, now: datetime) -> bool:
        row = self.rows.get((tenant_id, site_id))
        if row is None:
            return False
        row.state = state
        return True
