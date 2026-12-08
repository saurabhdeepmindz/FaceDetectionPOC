"""
@file     libs/sites/services/site_console_service.py
@module   Sites and groups
@description
  The sites calls of the console: list, add, rename, deactivate and activate.
  In plain words: a tenant Administrator or Viewer reads their own tenant's entries; only an Administrator changes them; a name is 3 to 60 plain characters, unique ignoring case and spaces, at most 100 entries; another tenant's entry and an unknown one give the same 403.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-001-BE-03
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import re
import uuid
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.common import (
    ClockService,
    ConflictException,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.sites.models.site_model import ACTIVE, DEACTIVATED, SiteModel
from libs.sites.repositories.site.contract import SiteRepository

MAX_ENTRIES = 100
SHOW_LIMIT = 100
STATES = (ACTIVE, DEACTIVATED)
NAME_FORM = re.compile(r"[^\x00-\x1f\x7f<>\"'`;\\]{3,60}\Z")
TRANSITIONS = frozenset({(ACTIVE, DEACTIVATED), (DEACTIVATED, ACTIVE)})


class SiteConsoleService:
    """
    @class SiteConsoleService
    @story US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
    @subtask ST-TEN04-001-BE-03
    @contract C-TEN04-01
    @owasp A01 A03 AC-SEC-TEN-11-01
    In plain words: `list_sites` answers `{items}` (identifier, name, state, employee count); `add`, `rename` and `set_state` answer the entry;
    a person who is not a tenant Administrator or Viewer of a tenant is 403 (a Viewer may only read); a bad name is 400; a name already used or too many entries is 409 with a hint;
    the identifier is made by the server and never changes; a deactivated entry keeps its employees.
    @dependencies UnitOfWorkService, SiteRepository, audit writer
    Class RTM: US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004 | ST-TEN04-001-BE-03 | C-TEN04-01 | A01 A03 AC-SEC-TEN-11-01
    """

    def __init__(self, unit: Any, bound: Callable[[Any], SiteRepository], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._bound, self._audit, self._clock = unit, bound, audit, clock or ClockService()

    async def list_sites(self, actor: Principal, state: object = "all") -> dict[str, list[dict[str, Any]]]:
        tenant = self._tenant(actor, change=False)
        if state not in ("all", *STATES):
            raise InvalidRequestException([("state", "invalid")])

        async def act(session: Any) -> list[dict[str, Any]]:
            return [_view(site, n) for site, n in await self._bound(session).list_for_tenant(tenant, None if state == "all" else str(state), SHOW_LIMIT)]

        return {"items": (await self._unit.run(self._scope(actor, tenant), [act]))[0]}

    async def add(self, actor: Principal, name: object) -> dict[str, Any]:
        tenant = self._tenant(actor, change=True)
        text, key = _name(name)

        async def act(session: Any) -> dict[str, Any]:
            repo = self._bound(session)
            if await repo.count_for_tenant(tenant) >= MAX_ENTRIES:
                raise ConflictException("too_many")
            if await repo.find_by_name_key(tenant, key) is not None:
                raise ConflictException("duplicate_name")
            site = await repo.insert(SiteModel(tenant_id=tenant, site_id="grp_" + uuid.uuid4().hex[:20], name=text, name_key=key, state=ACTIVE))
            await self._record(actor, tenant, "site_added", site.site_id, {"name": text})
            return _view(site, 0)

        return (await self._unit.run(self._scope(actor, tenant), [act]))[0]

    async def rename(self, actor: Principal, site_id: str, name: object) -> dict[str, Any]:
        tenant = self._tenant(actor, change=True)
        text, key = _name(name)

        async def act(session: Any) -> dict[str, Any]:
            repo = self._bound(session)
            site = await self._mine(repo, tenant, site_id)
            other = await repo.find_by_name_key(tenant, key)
            if other is not None and other.site_id != site_id:
                raise ConflictException("duplicate_name")
            before = site.name
            await repo.set_name(tenant, site_id, text, key, self._clock.now_utc())
            await self._record(actor, tenant, "site_renamed", site_id, {"from": before, "to": text})
            return _view(site, 0) | {"name": text}

        return (await self._unit.run(self._scope(actor, tenant), [act]))[0]

    async def set_state(self, actor: Principal, site_id: str, state: object) -> dict[str, Any]:
        tenant = self._tenant(actor, change=True)
        if state not in STATES:
            raise InvalidRequestException([("state", "invalid")])

        async def act(session: Any) -> dict[str, Any]:
            repo = self._bound(session)
            site = await self._mine(repo, tenant, site_id)
            if (site.state, state) not in TRANSITIONS:
                raise ConflictException("invalid_transition")
            await repo.set_state(tenant, site_id, str(state), self._clock.now_utc())
            await self._record(actor, tenant, "site_" + ("deactivated" if state == DEACTIVATED else "activated"), site_id, {})
            return _view(site, 0) | {"state": state}

        return (await self._unit.run(self._scope(actor, tenant), [act]))[0]

    def assert_may_change(self, actor: Principal) -> None:
        """Refuses a person who may not change entries; the router calls it before it reads the Idempotency-Key."""
        self._tenant(actor, change=True)

    @staticmethod
    def _scope(actor: Principal, tenant: uuid.UUID) -> TenantScope:
        return TenantScope.for_tenant(str(tenant), str(actor.subject_id))

    @staticmethod
    def _tenant(actor: Principal, change: bool) -> uuid.UUID:
        try:
            role = int(actor.role)
            tenant = uuid.UUID(str(actor.tenant_id))
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        allowed = (int(RoleCode.TENANT_ADMIN),) if change else (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER))
        if role not in allowed:
            raise ForbiddenException("role_not_allowed")
        return tenant

    @staticmethod
    async def _mine(repo: SiteRepository, tenant: uuid.UUID, site_id: str) -> SiteModel:
        site = await repo.find(tenant, site_id) if isinstance(site_id, str) else None
        if site is None:
            raise ForbiddenException("site_unknown")
        return site

    async def _record(self, actor: Principal, tenant: uuid.UUID, event: str, site_id: str, details: dict[str, Any]) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=site_id, result="success", tenant_id=tenant, details={"event": event, **details})


def _name(value: object) -> tuple[str, str]:
    if not isinstance(value, str) or NAME_FORM.match(value.strip()) is None:
        raise InvalidRequestException([("name", "invalid")])
    text = value.strip()
    return text, "".join(text.lower().split())


def _view(site: SiteModel, employees: int) -> dict[str, Any]:
    return {"site_id": site.site_id, "name": site.name, "state": site.state, "employee_count": employees}
