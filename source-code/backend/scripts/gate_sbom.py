"""
@file     scripts/gate_sbom.py
@module   Configuration and delivery
@description
  Writes the component list (direct and indirect, with versions) to build/sbom/<release>/ for the back end
  and the console, and fails when a list is missing, empty or has a component without a version.
  In plain words: for every release it makes a parts list of all software we ship, and refuses the release
  when the list is missing or incomplete.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_sbom.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-04
"""
import json
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

RELEASE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
Runner = Callable[[str, Path], tuple[int, str]]
# component name -> folder (from the repository root) the generator runs in
COMPONENTS = {"backend": ".", "console": "../frontend"}


def _run_generator(component: str, cwd: Path) -> tuple[int, str]:
    """Runs the fixed list generator of one component (no shell); the CycloneDX JSON comes on stdout."""
    try:
        if component == "backend":
            done = subprocess.run([shutil.which("cyclonedx-py") or "cyclonedx-py", "environment", "--output-format", "JSON"], cwd=cwd,
                                  check=False, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        else:
            done = subprocess.run([shutil.which("npx") or "npx", "--no-install", "cyclonedx-npm"], cwd=cwd, check=False,
                                  capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    except OSError:
        return 127, ""  # the generator is not installed: a finding, not a crash
    return done.returncode, done.stdout


class SbomGate:
    """
    @class SbomGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-04
    @owasp A06 AC-SEC-PLT-33
    In plain words: writes the component list (direct and indirect, with versions) to the build folder.
    @dependencies cyclonedx-bom
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-04 | no contract | A06 AC-SEC-PLT-33
    """

    def __init__(self, root: str | Path = ".", runner: Runner | None = None) -> None:
        self._root = Path(root).resolve()
        self._runner = runner or _run_generator

    def run(self, release: str) -> list[str]:
        """
        @method SbomGate.run
        @story US-SEC01-023
        Writes bom.json for back end and console under build/sbom/<release>/ (uses cyclonedx-bom).
        Returns the findings; an empty list means the gate passes.
        """
        if not RELEASE_NAME.fullmatch(release or ""):
            return ["sbom: release name is not a safe folder name"]
        out_dir = self._root / "build" / "sbom" / release
        findings: list[str] = []
        for name, folder in COMPONENTS.items():
            (out_dir / name).mkdir(parents=True, exist_ok=True)
            code, output = self._runner(name, (self._root / folder).resolve())
            if code != 0:
                findings.append(f"sbom: {name}: the list generator stopped with code {code}")
                continue
            (out_dir / name / "bom.json").write_text(output, encoding="utf-8")
            findings.extend(self._check(name, out_dir / name / "bom.json"))
        return findings

    def _check(self, name: str, bom: Path) -> list[str]:
        """Checks one written list: readable, CycloneDX, not empty, every component has a version."""
        try:
            data = json.loads(bom.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return [f"sbom: {name}: bom.json is missing or unreadable"]
        if not isinstance(data, dict) or data.get("bomFormat") != "CycloneDX":
            return [f"sbom: {name}: bom.json is not a CycloneDX list"]
        parts = data.get("components") or []
        if not parts:
            return [f"sbom: {name}: the component list is empty"]
        unversioned = [p.get("name", "?") for p in parts if not p.get("version")]
        return [f"sbom: {name}: component without a version: {n}" for n in unversioned]


def main(argv: list[str]) -> int:
    release = argv[1] if len(argv) > 1 else ""
    findings = SbomGate().run(release)
    for line in findings:
        print(line)
    print("SBOM gate: FAIL" if findings else "SBOM gate: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
