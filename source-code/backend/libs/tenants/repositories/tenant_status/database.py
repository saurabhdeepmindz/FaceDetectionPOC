"""
@file     libs/tenants/repositories/tenant_status/database.py
@module   Platform tenants
@description
  Reads the status and sandbox flag of one tenant from the tenants table (TenantStatusPort).
  In plain words: opens a short session for each call, reads one row with a bound id, returns None for an unknown tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (item 3 wiring; change-list item 89)
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
"""
import uuid
from collections.abc import Callable
from typing import Any

from sqlalchemy import text

from libs.tenants.ports.tenant_status_port import TenantState

SQL = text("SELECT status, sandbox FROM tenants WHERE id = :id")


class DatabaseTenantStatus:
    """
    @class DatabaseTenantStatus
    @story US-API01-007
    @subtask ST-API01-007-BE-07
    In plain words: `describe(tenant_id)` is the TenantState or None; a database failure is raised, not hidden (the gate then refuses with 503).
    @dependencies async session factory
    Class RTM: US-API01-007 | ST-API01-007-BE-07 | no contract
    """

    def __init__(self, session_factory: Callable[[], Any]) -> None:
        self._factory = session_factory

    async def describe(self, tenant_id: str) -> TenantState | None:
        try:
            key = uuid.UUID(str(tenant_id))
        except ValueError:
            return None
        async with self._factory() as session:
            row = (await session.execute(SQL, {"id": key})).first()
        return None if row is None else TenantState(status=row[0], sandbox=bool(row[1]))
