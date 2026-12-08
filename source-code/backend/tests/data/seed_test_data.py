"""
@file    seed_test_data.py
@module  tests
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  skeleton

Builds a named test data set from datasets.json. Usage:
    ENVIRONMENT=test python seed_test_data.py <set|all> [--dry-run] [--yes]
Sets: accounts tenants states masters employees check-log evaluations volumes (volumes only with --yes).
Rules: refuses to run unless ENVIRONMENT is test or staging; repeatable (create or update by key);
prints the counts after a run. The write step is not wired yet: it needs the admin_api and the
tables. Until then only --dry-run does anything, so the counts and the guard can already be checked.
"""
import json
import os
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "datasets.json").read_text(encoding="utf-8"))
SETS = [s["name"] for s in DATA["sets"]]


def guard() -> None:
    g = DATA["environment_guard"]
    if os.environ.get(g["variable"]) not in g["allowed"]:
        sys.exit(f"REFUSED: {g['variable']} must be one of {g['allowed']}; test data never goes anywhere else.")


def counts(name: str) -> dict:
    if name == "accounts":
        return {"accounts": sum(1 for a in DATA["accounts"] if not a["id"].startswith("ACC-S"))}
    if name == "tenants":
        return {"tenants": len(DATA["tenants"])}
    if name == "states":
        return {"accounts in a special case": sum(1 for a in DATA["accounts"] if a["id"].startswith("ACC-S"))}
    if name == "masters":
        return {"groups": len(DATA["masters"]["groups"]), "api_keys": len(DATA["masters"]["api_keys"])}
    if name == "employees":
        return {"employees": sum(v["count"] for v in DATA["employees"].values())}
    if name == "check-log":
        return {"check rows": DATA["check_log"]["rows"]}
    if name == "evaluations":
        return {"evaluation runs": len(DATA["evaluation_runs"])}
    if name == "enrollment-quality":
        return {"labelled cases": len(DATA["enrollment_quality"]["cases"])}
    if name == "volumes":
        return {"employees": DATA["volume"]["employees"], "check rows": DATA["volume"]["check_rows"]}
    sys.exit(f"unknown set {name}; choose from {SETS} or all")


def main(argv: list[str]) -> None:
    guard()
    args = [a for a in argv if not a.startswith("--")]
    names = SETS if (not args or args[0] == "all") else [args[0]]
    if "volumes" in names and args[:1] == ["all"] and "--yes" not in argv:
        names = [n for n in names if n != "volumes"]
    if names == ["volumes"] and "--yes" not in argv:
        sys.exit("volumes is built only when asked: add --yes")
    for n in names:
        c = counts(n)
        if "--dry-run" not in argv:
            sys.exit("REFUSED: the write step is not wired yet (needs admin_api and the tables); use --dry-run")
        print(f"[dry-run] {n}: " + ", ".join(f"{k} {v}" for k, v in c.items()))


if __name__ == "__main__":
    main(sys.argv[1:])
