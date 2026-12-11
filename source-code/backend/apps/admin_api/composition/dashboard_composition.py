"""
@file     apps/admin_api/composition/dashboard_composition.py
@module   Tenant dashboard
@description
  DashboardComposition.
  In plain words: joins the dashboard service to the audit writer, the tenant status and the usage read, and gives the kpis router.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-007
@subtask  ST-TEN01-003-BE-14
@contract C-TEN01-03, C-TEN01-06
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.monitoring import build_accuracy_router, build_kpis_router, build_platform_dashboard_router, build_report_jobs_router, build_reports_router
from config.security_settings import SecuritySettings
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import PerCallRepositoryService, UnitOfWorkService
from libs.parameters import ParameterReaderService, ParameterStoreDatabaseRepository
from libs.policy import PolicyService, PolicyValueDatabaseRepository
from libs.telemetry import (
    AccuracyDashboardService,
    AccuracyReadDatabaseRepository,
    DashboardReadDatabaseRepository,
    DashboardService,
    PlatformDashboardReadDatabaseRepository,
    PlatformDashboardService,
    ReportJobDatabaseRepository,
    ReportJobService,
    ReportService,
    ReportWorkerService,
    SignedLinkService,
)
from libs.tenants import DatabaseTenantStatus
from libs.usage import IstDayService, UsageReadDatabaseRepository


class DashboardComposition:
    """
    @class DashboardComposition
    @story US-TEN01-003, US-TEN01-007
    @subtask ST-TEN01-003-BE-14
    @contract C-TEN01-03, C-TEN01-06
    In plain words: `routers()` gives the kpis router; the allowance and the checks of the month come from the usage read of the tenant usage page, so the two always agree.
    @dependencies DashboardService, UnitOfWorkService, SessionAuditWriter, DatabaseTenantStatus, UsageReadDatabaseRepository
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-14 | C-TEN01-03 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        status = DatabaseTenantStatus(self._factory)

        async def status_of(tenant: uuid.UUID) -> str | None:
            state = await status.describe(str(tenant))
            return None if state is None else state.status

        async def usage_of(session: Any, tenant: uuid.UUID) -> tuple[int | None, int]:
            repo = UsageReadDatabaseRepository(session)
            month = IstDayService.day_of(self._clock.now_utc()).replace(day=1)
            totals = await repo.month_totals(tenant, month)
            return await repo.allowance(tenant), 0 if totals is None else totals[0]

        async def audit(actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any]) -> None:
            await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

        reader = ParameterReaderService(UnitOfWorkService(self._factory), ParameterStoreDatabaseRepository)
        service = DashboardService(UnitOfWorkService(self._factory), DashboardReadDatabaseRepository, status_of, usage_of, audit, self._clock, default_days_of=lambda tenant: reader.value_for(tenant, "dashboard_default_days"))
        policy = PolicyService(UnitOfWorkService(self._factory), PolicyValueDatabaseRepository, audit, self._clock)

        async def strictness_of(tenant: uuid.UUID) -> float:
            return float((await policy.values_for_checks(tenant)).match_threshold)

        accuracy = AccuracyDashboardService(UnitOfWorkService(self._factory), AccuracyReadDatabaseRepository, strictness_of, audit, self._clock)
        platform = PlatformDashboardService(UnitOfWorkService(self._factory), PlatformDashboardReadDatabaseRepository, self._clock)
        reports = ReportService(UnitOfWorkService(self._factory), DashboardReadDatabaseRepository, audit, self._clock)
        jobs = ReportJobService(UnitOfWorkService(self._factory), ReportJobDatabaseRepository, reports, self._links(), audit, self._clock)
        return [build_kpis_router(service, self._principal_of), build_accuracy_router(accuracy, self._principal_of), build_reports_router(reports, self._principal_of),
                build_report_jobs_router(jobs, self._principal_of), build_platform_dashboard_router(platform, self._principal_of)]

    def _links(self) -> SignedLinkService:
        """The signer of the download links; its key is made from the audit key for this purpose alone."""
        key = self._settings.audit_hmac_key
        return SignedLinkService(b"" if key is None else key.get_secret_value().encode("utf-8"), self._clock)

    def report_worker(self) -> ReportWorkerService:
        """R120: the worker that builds queued reports, makes the jobs of due schedules and empties old reports, to run beside the API."""
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)

        async def audit(actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any]) -> None:
            await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

        reports = ReportService(UnitOfWorkService(self._factory), DashboardReadDatabaseRepository, audit, self._clock)
        return ReportWorkerService(UnitOfWorkService(self._factory), ReportJobDatabaseRepository, PerCallRepositoryService(self._factory, ReportJobDatabaseRepository), reports, audit, self._clock)
