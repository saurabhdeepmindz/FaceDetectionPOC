"""
@file     scripts/dashboard_speed_check.py
@module   Tenant dashboard
@description
  Measures how long the dashboard reads take on a check log of a chosen size, on real PostgreSQL.
  In plain words: fills a throwaway database with made-up checks of one made-up tenant (counts and times only; no photo, no person), runs each dashboard read for a 1, 7 and 31 day window five times as the tenant, and prints the fastest, the middle and the slowest time of each. It tells whether the dashboard needs the hourly roll-up of the LLD (EPIC-TEN-01).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-006
@subtask  ST-TEN01-006-BE-10
@owasp    A04
"""
import asyncio
import os
import statistics
import sys
import time
import uuid
from datetime import datetime, timedelta, timezone

from sqlalchemy import create_engine, text

from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.telemetry import DashboardReadDatabaseRepository, Window

IST = timezone(timedelta(hours=5, minutes=30))
TENANT = uuid.uuid4()
RUNS = 5
SEED = text(
    "INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, is_test) "
    "SELECT now() - (random() * interval '92 days'), :t, 'fdk_speed', 'grp_' || (g % 5), CASE WHEN g % 3 = 0 THEN 'identify' ELSE 'verify' END, "
    "CASE WHEN r < 0.65 THEN 'matched' WHEN r < 0.90 THEN 'not_matched' WHEN r < 0.98 THEN 'refused' ELSE 'error' END, "
    "CASE WHEN r >= 0.90 AND r < 0.98 THEN (ARRAY['FACE_TOO_SMALL','NO_FACE','SPOOF_SUSPECTED','POOR_LIGHT'])[1 + g % 4] ELSE NULL END, "
    "md5(g::text), json_build_object('total', 80 + random() * 320), '{}'::json, g % 100 = 0 "
    "FROM (SELECT g, random() AS r FROM generate_series(1, :n) AS g) s"
)


def _seed(owner_url: str, rows: int) -> None:
    engine = create_engine(owner_url)
    with engine.begin() as c:
        c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'speed-check')"), {"t": str(TENANT)})
        c.execute(SEED, {"t": str(TENANT), "n": rows})
    with engine.connect().execution_options(isolation_level="AUTOCOMMIT") as c:
        c.execute(text("ANALYZE check_log"))


def _clean(owner_url: str) -> None:
    with create_engine(owner_url).begin() as c:
        c.execute(text("DELETE FROM check_log WHERE tenant_id = :t"), {"t": str(TENANT)})
        c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(TENANT)})


async def _measure(app_url: str, days: int, step: str) -> dict[str, list[float]]:
    unit = UnitOfWorkService(create_session_factory(app_url))
    today = datetime.now(IST).replace(hour=0, minute=0, second=0, microsecond=0)
    window = Window(today - timedelta(days=days - 1), today + timedelta(days=1), None)
    times: dict[str, list[float]] = {"figures": [], "reasons": [], "extras": [], f"series ({step})": [], "has_data": []}

    async def once(session) -> None:
        repo = DashboardReadDatabaseRepository(session)
        for name, call in (("figures", lambda: repo.figures(window)), ("reasons", lambda: repo.reasons(window, 20)), ("extras", lambda: repo.extras(window)),
                           (f"series ({step})", lambda: repo.series(window, step)), ("has_data", repo.has_data)):
            started = time.perf_counter()
            await call()
            times[name].append((time.perf_counter() - started) * 1000)

    for _ in range(RUNS):
        await unit.run(TenantScope.for_tenant(str(TENANT), "speed-check"), [once])
    return times


def main() -> int:
    owner, app = os.environ["FDAPI_PG_OWNER_URL"].strip(), os.environ["FDAPI_PG_APP_URL"].strip()
    rows = int(sys.argv[1]) if len(sys.argv) > 1 else 3_000_000
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    started = time.perf_counter()
    _seed(owner, rows)
    print(f"# Dashboard read speed on {rows:,} checks over 92 days (seeded in {time.perf_counter() - started:.0f} s)\n")
    print("| Window | Read | Fastest ms | Middle ms | Slowest ms |\n|---|---|---|---|---|")
    worst = 0.0
    try:
        for days, step in ((1, "hour"), (7, "day"), (31, "day")):
            for name, values in asyncio.run(_measure(app, days, step)).items():
                worst = max(worst, max(values))
                print(f"| {days} day{'s' if days > 1 else ''} | {name} | {min(values):.0f} | {statistics.median(values):.0f} | {max(values):.0f} |")
    finally:
        _clean(owner)
    print(f"\nSlowest single read: {worst:.0f} ms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
