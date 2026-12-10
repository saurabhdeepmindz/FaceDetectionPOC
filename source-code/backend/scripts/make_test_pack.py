"""
@file     scripts/make_test_pack.py
@module   Operations
@description
  Makes a test pack: a table of every test case of an epic found in the code (id, kind, file), with the result of the release run named in the header.
  In plain words: `python scripts/make_test_pack.py --title "Sign-in security pack" --prefix TC-LGN01- --kinds S --run "R75 gate 2026-12-09: all passed" --out pack.md` lists
  the cases the tests carry as `@tc` or in a test name; it reads source files only and runs nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-023
@subtask  ST-LGN01-023-IN-01
@owasp   A09
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # source-code
FOLDERS = ("backend/libs", "backend/apps", "backend/tests", "backend/config", "backend/scripts", "capture-agent", "frontend/src", "frontend/tests")
SKIP = {"node_modules", ".venv", ".next", "__pycache__", "test-results"}
SUFFIXES = {".py", ".ts", ".tsx"}
KIND = {"J": "unit", "P": "API", "E": "end to end", "C": "contract", "S": "security", "F": "front-end unit", "A": "agent", "U": "UX"}
ID = re.compile(r"TC-[A-Z0-9]+-\d{3}-([A-Z])\d{2}")


def collect(prefix: str, kinds: str, root: Path = ROOT) -> dict[str, set[str]]:
    """Maps each case id that starts with `prefix` (and has one of `kinds`) to the files that carry it."""
    found: dict[str, set[str]] = defaultdict(set)
    for folder in FOLDERS:
        base = root / folder
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.suffix not in SUFFIXES or not path.is_file() or any(part in SKIP for part in path.parts):
                continue
            if not (path.name.startswith("test_") or ".test." in path.name or ".spec." in path.name or "tests" in path.parts or path.name.endswith("_test.py")):
                continue
            for match in re.finditer(re.escape(prefix) + r"\d{3}-[A-Z]\d{2}", path.read_text(encoding="utf-8", errors="ignore")):
                case = match.group(0)
                letter = ID.fullmatch(case)
                if letter and (not kinds or letter.group(1) in kinds):
                    found[case].add(path.relative_to(root).as_posix())
    return found


def render(title: str, prefix: str, kinds: str, run: str, found: dict[str, set[str]]) -> str:
    lines = [f"# {title}", "", f"Cases of `{prefix}*`" + (f", kinds {', '.join(kinds)}" if kinds else "") + f". Result: {run}.", "", f"{len(found)} cases in {len({f for fs in found.values() for f in fs})} files.", "",
             "| Case | Kind | Files |", "|---|---|---|"]
    for case in sorted(found):
        letter = ID.fullmatch(case).group(1) if ID.fullmatch(case) else "?"  # type: ignore[union-attr]
        lines.append(f"| {case} | {KIND.get(letter, letter)} | {'<br>'.join(f'`{f}`' for f in sorted(found[case]))} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Make a test pack from the cases in the code.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--kinds", default="")
    parser.add_argument("--run", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv[1:])
    found = collect(args.prefix, args.kinds)
    if not found:
        sys.stderr.write("No case found for that prefix.\n")
        return 1
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(render(args.title, args.prefix, args.kinds, args.run, found), encoding="utf-8")
    sys.stdout.write(f"{len(found)} cases written to {args.out}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
