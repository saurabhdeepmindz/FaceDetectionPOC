"""
@file     libs/telemetry/repositories/platform_dashboard_read/fakes.py
@module   Platform dashboard
@description
  An in-memory platform dashboard read for the tests.
  In plain words: returns the figures it was given, filtered by tenant, so the service and the route can be tested without a database.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020
@subtask  ST-PLT03-020-BE-04
"""
import uuid
from datetime import datetime

from libs.telemetry.repositories.dashboard_read.contract import Point, Series
from libs.telemetry.repositories.platform_dashboard_read.contract import (
    PlatformDashboardReadRepository,
    PlatformExtras,
    PlatformFigures,
    PlatformWindow,
    TenantChoice,
    TenantFigures,
)

T1, T2 = uuid.UUID(int=1), uuid.UUID(int=2)
ROWS = [TenantFigures(T1, "Alpha Co", "ALPHA", 60, 4, 3, 2, 210.0), TenantFigures(T2, "Beta Co", "BETA", 30, 1, 1, 0, 180.0)]


class FakePlatformDashboardRead(PlatformDashboardReadRepository):
    """
    @class FakePlatformDashboardRead
    @story US-PLT03-020
    @subtask ST-PLT03-020-BE-04
    In plain words: two tenants; asking for one tenant gives only its row and figures; `seen` records the windows asked.
    @dependencies none
    Class RTM: US-PLT03-020 | ST-PLT03-020-BE-04 | no contract | no owasp
    """

    def __init__(self) -> None:
        self.seen: list[PlatformWindow] = []

    async def figures(self, window: PlatformWindow) -> PlatformFigures:
        self.seen.append(window)
        rows = [r for r in ROWS if window.tenant in (None, r.tenant_id)]
        return PlatformFigures(sum(r.checks for r in rows) - 5 * len(rows), 5 * len(rows), sum(r.refused for r in rows), sum(r.roaming for r in rows), sum(r.spoof for r in rows), 240.0, 150.0, len(rows))

    async def series(self, window: PlatformWindow, step: str) -> Series:
        return Series(step, [Point(datetime(2026, 12, 11, 10, 0), 12, 140.0, 250.0), Point(datetime(2026, 12, 11, 11, 0), 20, 150.0, 260.0)])

    async def reasons(self, window: PlatformWindow, limit: int) -> PlatformExtras:
        return PlatformExtras([("ROAMING_TOO_FAR", 3), ("SPOOF_DETECTED_PASSIVE_PAD", 2)])

    async def tenant_rows(self, window: PlatformWindow, limit: int) -> list[TenantFigures]:
        return [r for r in ROWS if window.tenant in (None, r.tenant_id)][:limit]

    async def tenants(self) -> list[TenantChoice]:
        return [TenantChoice(r.tenant_id, r.name, r.code) for r in ROWS]
