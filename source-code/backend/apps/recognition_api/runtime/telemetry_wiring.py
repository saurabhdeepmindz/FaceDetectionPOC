"""
@file     apps/recognition_api/runtime/telemetry_wiring.py
@module   Platform runtime
@description
  Builds the dashboard service the key-based telemetry routes use.
  In plain words: the same `DashboardService` as the console, on the same database reads; nothing is written (the audit step of an export is never reached because the routes offer no export).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none (R87)
@lld-synced v0.1
@status   built
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-15
"""
import uuid
from typing import Any

from libs.common import ClockService
from libs.database import UnitOfWorkService
from libs.telemetry import DashboardReadDatabaseRepository, DashboardService
from libs.tenants import DatabaseTenantStatus
from libs.usage import IstDayService, UsageReadDatabaseRepository


def build_dashboard(factory: Any, clock: ClockService | None = None) -> DashboardService:
    """The dashboard service on the database of the device API."""
    clock = clock or ClockService()
    status = DatabaseTenantStatus(factory)

    async def status_of(tenant: uuid.UUID) -> str | None:
        state = await status.describe(str(tenant))
        return None if state is None else state.status

    async def usage_of(session: Any, tenant: uuid.UUID) -> tuple[int | None, int]:
        repo = UsageReadDatabaseRepository(session)
        month = IstDayService.day_of(clock.now_utc()).replace(day=1)
        totals = await repo.month_totals(tenant, month)
        return await repo.allowance(tenant), 0 if totals is None else totals[0]

    async def no_audit(*_: Any) -> None:
        return None

    return DashboardService(UnitOfWorkService(factory), DashboardReadDatabaseRepository, status_of, usage_of, no_audit, clock)
