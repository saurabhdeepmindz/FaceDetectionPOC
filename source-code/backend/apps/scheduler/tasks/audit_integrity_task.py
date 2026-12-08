"""
@file     apps/scheduler/tasks/audit_integrity_task.py
@module   Audit and logging
@description
  Nightly check of the audit log: row MACs and daily seals of the last day for every tenant.
  In plain words: checks yesterday's audit entries for every tenant, seals the day, and raises the alert counter on a break.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/scheduler/tasks/audit_integrity_task.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-07
"""
import uuid
from collections.abc import Awaitable, Callable
from datetime import UTC, datetime, timedelta

from libs.audit import AuditVerifyService
from libs.common import ClockService
from libs.observability import MetricsService

TenantLister = Callable[[], Awaitable[list[uuid.UUID | None]]]


class AuditIntegrityTask:
    """
    @class AuditIntegrityTask
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-07
    In plain words: nightly check of the last UTC day for every tenant; a break raises the alert counter.
    @dependencies AuditVerifyService, MetricsService, ClockService
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-07 | no contract
    """

    def __init__(self, verify: AuditVerifyService, metrics: MetricsService, clock: ClockService,
                 tenants: TenantLister) -> None:
        self._verify, self._metrics, self._clock, self._tenants = verify, metrics, clock, tenants

    async def run(self) -> list[dict]:
        """
        @method AuditIntegrityTask.run
        @story US-SEC01-018
        Returns the findings (tenant and first broken entry) of yesterday; each one raises the counter once.
        A day that is clean is sealed (a day already sealed is left as it is).
        """
        today = self._clock.now_utc().astimezone(UTC).date()
        start = datetime(today.year, today.month, today.day, tzinfo=UTC) - timedelta(days=1)
        findings: list[dict] = []
        for tenant in await self._tenants():
            found = await self._verify.verify_chain(tenant, start, start + timedelta(days=1))
            if found is None:
                found = await self._seal(tenant, start)
            if found is not None:
                self._metrics.count_audit_chain_broken()
                findings.append({"tenant_id": tenant, **found})
        return findings

    async def _seal(self, tenant: uuid.UUID | None, start: datetime) -> dict | None:
        try:
            await self._verify.seal_day(tenant, start.date())
        except PermissionError:
            return None
        except ValueError:
            return {"entry_id": None, "reason": "mac_mismatch"}
        return None
