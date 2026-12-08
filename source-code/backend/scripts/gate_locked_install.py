"""
@file     scripts/gate_locked_install.py
@module   Configuration and delivery
@description
  Install only from the lock file with hashes from the approved registry; a mismatch stops the build.
  In plain words: before the build installs anything, the gate reads the lock files, refuses any package
  that comes from somewhere else or has no hash, then installs strictly from the lock files.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_locked_install.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-01
"""
import json
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable
from pathlib import Path

PY_REGISTRY = "https://pypi.org/simple"
NPM_REGISTRY = "https://registry.npmjs.org/"
Runner = Callable[[str, Path], int]


def _run_step(step: str, cwd: Path) -> int:
    """Runs one fixed install step (no shell): `uv sync --frozen` or `npm ci`."""
    try:
        if step == "uv-sync":
            return subprocess.run(["uv", "sync", "--frozen"], cwd=cwd, check=False, timeout=1800).returncode
        return subprocess.run([shutil.which("npm") or "npm", "ci"], cwd=cwd, check=False, timeout=1800).returncode  # npm is a .cmd file on Windows
    except OSError:
        return 127  # the tool is not installed: a finding, not a crash


def _read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return None


def _hash_missing(entry: dict) -> bool:
    files = list(entry.get("wheels") or [])
    if entry.get("sdist"):
        files.append(entry["sdist"])
    return not files or any(not str(f.get("hash", "")).startswith("sha256:") for f in files)


class LockedInstallGate:
    """
    @class LockedInstallGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-01
    @owasp A06 AC-SEC-PLT-34
    In plain words: install only from the lock file with hashes from the approved registry; a mismatch stops the build.
    @dependencies uv.lock
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-01 | no contract | A06 AC-SEC-PLT-34
    """

    def __init__(self, root: str | Path = ".", console_dir: str | Path | None = None,
                 runner: Runner | None = None) -> None:
        self._root = Path(root).resolve()
        self._console = Path(console_dir).resolve() if console_dir else self._root.parent / "frontend"
        self._runner = runner or _run_step

    def run(self) -> list[str]:
        """
        @method LockedInstallGate.run
        @story US-SEC01-024
        Reads both lock files, then runs `uv sync --frozen` and `npm ci` (uses uv.lock and the console
        lock file). Returns the findings; any finding, or an install that stops on a hash mismatch, fails the build.
        """
        findings = self.check_uv_lock(self._root / "uv.lock")
        has_console = (self._console / "package.json").exists()
        if has_console:
            findings.extend(self.check_npm_lock(self._console / "package-lock.json"))
        if findings:
            return findings
        if self._runner("uv-sync", self._root) != 0:
            findings.append("locked-install: uv sync --frozen stopped (hash mismatch or lock out of date)")
        if has_console and self._runner("npm-ci", self._console) != 0:
            findings.append("locked-install: npm ci stopped (integrity mismatch or lock out of date)")
        return findings

    def check_uv_lock(self, path: Path) -> list[str]:
        """Every package of uv.lock comes from the approved registry and carries sha256 hashes."""
        text = _read(path)
        if text is None:
            return ["locked-install: uv.lock is missing"]
        try:
            packages = tomllib.loads(text).get("package", [])
        except tomllib.TOMLDecodeError:
            return ["locked-install: uv.lock is not readable"]
        found = []
        for pkg in packages:
            source = pkg.get("source") or {}
            if "virtual" in source or "editable" in source:
                continue
            name = pkg.get("name", "?")
            if source.get("registry") != PY_REGISTRY:
                found.append(f"locked-install: uv.lock: {name} is not from the approved registry")
            elif _hash_missing(pkg):
                found.append(f"locked-install: uv.lock: {name} has no sha256 hash")
        return found

    def check_npm_lock(self, path: Path) -> list[str]:
        """Every package of the console lock file is from the approved registry with an integrity value."""
        text = _read(path)
        if text is None:
            return ["locked-install: console lock file is missing"]
        try:
            packages = json.loads(text).get("packages", {})
        except ValueError:
            return ["locked-install: console lock file is not readable"]
        found = []
        for key, entry in packages.items():
            if not key or entry.get("link"):
                continue
            if not str(entry.get("resolved", "")).startswith(NPM_REGISTRY):
                found.append(f"locked-install: console lock: {key} is not from the approved registry")
            elif not entry.get("integrity"):
                found.append(f"locked-install: console lock: {key} has no integrity hash")
        return found


def main(argv: list[str]) -> int:
    findings = LockedInstallGate(argv[1] if len(argv) > 1 else ".").run()
    for line in findings:
        print(line)
    print("Locked install gate: FAIL" if findings else "Locked install gate: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
