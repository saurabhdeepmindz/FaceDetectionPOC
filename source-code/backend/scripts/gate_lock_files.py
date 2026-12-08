"""
@file     scripts/gate_lock_files.py
@module   Configuration and delivery
@description
  Lock file gate: lock files exist and are in step with the dependency files; the update schedule file is present.
  In plain words: every package named in `pyproject.toml` and `package.json` must be in its lock file, and
  `renovate.json` must say when updates are made.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_lock_files.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-03
"""
import json
import re
import sys
import tomllib
from pathlib import Path

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from scripts.gate_common import GateResult

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


class LockFileGate:
    """
    @class LockFileGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-03
    @owasp A06 AC-SEC-PLT-32
    In plain words: fails the build when versions are not locked or no update schedule is set.
    @dependencies GateResult
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-03 | no contract | A06 AC-SEC-PLT-32
    """

    def run(self, root=".") -> GateResult:
        """
        @method LockFileGate.run
        @story US-SEC01-023
        Locked versions and a scheduled update: `backend/uv.lock` and `frontend/package-lock.json` exist and name
        every dependency of their manifests; `renovate.json` exists and holds a schedule.
        """
        base = Path(root)
        pyproject, package = base / "backend" / "pyproject.toml", base / "frontend" / "package.json"
        findings: list[str] = []
        if not pyproject.exists() and not package.exists():
            findings.append(f"{base}: no dependency file found (backend/pyproject.toml, frontend/package.json)")
        if pyproject.exists():
            findings += self._check_python(pyproject)
        if package.exists():
            findings += self._check_npm(package)
        findings += self._check_schedule(base / "renovate.json")
        return GateResult.fail(findings, "lock files not in order") if findings else GateResult.ok("locked and scheduled")

    def _check_python(self, pyproject: Path) -> list[str]:
        lock = pyproject.with_name("uv.lock")
        if not lock.exists():
            return [f"{lock}: missing (run `uv lock` and commit it)"]
        try:
            data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
            locked = {_norm(p["name"]) for p in tomllib.loads(lock.read_text(encoding="utf-8")).get("package", [])}
        except (tomllib.TOMLDecodeError, KeyError) as error:
            return [f"{lock}: cannot be read ({type(error).__name__})"]
        wanted = list(data.get("project", {}).get("dependencies", []))
        for group in data.get("dependency-groups", {}).values():
            wanted += [item for item in group if isinstance(item, str)]
        names = {_norm(m.group(0)) for item in wanted if (m := NAME.match(item))}
        return [f"{lock}: {name} is in pyproject.toml but not in the lock" for name in sorted(names - locked)]

    def _check_npm(self, package: Path) -> list[str]:
        lock = package.with_name("package-lock.json")
        if not lock.exists():
            return [f"{lock}: missing (run `npm install` and commit it)"]
        try:
            manifest = json.loads(package.read_text(encoding="utf-8"))
            packages = json.loads(lock.read_text(encoding="utf-8")).get("packages", {})
        except json.JSONDecodeError:
            return [f"{lock}: cannot be read (not JSON)"]
        wanted = {**manifest.get("dependencies", {}), **manifest.get("devDependencies", {})}
        return [f"{lock}: {name} is in package.json but not in the lock"
                for name in sorted(wanted) if f"node_modules/{name}" not in packages]

    def _check_schedule(self, path: Path) -> list[str]:
        if not path.exists():
            return [f"{path}: missing (the update schedule file)"]
        try:
            schedule = json.loads(path.read_text(encoding="utf-8")).get("schedule")
        except json.JSONDecodeError:
            return [f"{path}: cannot be read (not JSON)"]
        return [] if schedule else [f"{path}: has no schedule"]


def main(argv: list[str]) -> int:
    result = LockFileGate().run(argv[1] if len(argv) > 1 else ".")
    for finding in result.findings:
        print(finding)
    print(("PASS: " if result.passed else "FAIL: ") + result.message)
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
