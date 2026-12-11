"""
@file     scripts/route_inventory_report.py
@module   Acceptance
@description
  The route inventory of both APIs as a report for the acceptance round.
  In plain words: lists every route of the device API and the admin API with its method, path and who may use it (guarded, or on the written public list), and exits with 1 when a route is open without being on that list. The same walk as the security test, so the report and the test cannot disagree.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@pseudo-source none (R123)
@lld-synced v0.1
@status   built
@story    US-API09-007
@subtask  ST-API09-007-BE-01
@owasp    A01
"""
import argparse
import importlib
import sys
from pathlib import Path
from typing import Any

BACKEND = str(Path(__file__).resolve().parents[1])
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from libs.access import PublicRoutePolicy  # noqa: E402
from tests.security.helpers.route_inventory_helper import RouteInventoryHelper  # noqa: E402

APPS = (("device API", "apps.recognition_api.main"), ("admin API", "apps.admin_api.main"))


def inventory(app: Any, policy: Any | None = None) -> list[dict[str, str]]:
    """One row per method and path: guarded, public or OPEN (open and not on the list)."""
    policy, rows = policy or PublicRoutePolicy(), []
    for entry in sorted(RouteInventoryHelper().list_routes(app), key=lambda e: (e.path, e.method)):
        status = "guarded" if entry.guarded else ("public" if policy.is_public(entry.method, entry.path) else "OPEN")
        rows.append({"method": entry.method, "path": entry.path, "access": status})
    return rows


def render(sections: list[tuple[str, list[dict[str, str]]]]) -> str:
    lines = []
    for name, rows in sections:
        opened = [r for r in rows if r["access"] == "OPEN"]
        lines += [f"## {name}: {len(rows)} routes, {sum(r['access'] == 'guarded' for r in rows)} guarded, {sum(r['access'] == 'public' for r in rows)} public, {len(opened)} open", "",
                  "| Method | Path | Access |", "|---|---|---|", *[f"| {r['method']} | {r['path']} | {r['access']} |" for r in rows], ""]
    open_total = sum(r["access"] == "OPEN" for _, rows in sections for r in rows)
    lines.append(f"Result: {'PASS (no route is open outside the public list)' if open_total == 0 else f'FAIL ({open_total} open route(s))'}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Route inventory of both APIs.")
    ap.add_argument("--out", help="write the report to this file")
    args = ap.parse_args(argv)
    sections = [(name, inventory(importlib.import_module(module).create_app())) for name, module in APPS]
    text = render(sections)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    return 0 if all(r["access"] != "OPEN" for _, rows in sections for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
