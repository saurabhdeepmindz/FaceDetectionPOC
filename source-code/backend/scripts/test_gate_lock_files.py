"""
@file     scripts/test_gate_lock_files.py
@module   Configuration and delivery
@description
  Tests of the lock file gate.
  In plain words: builds small project folders and checks the gate fails when a lock file is missing, out of step
  with the dependency file, or when no update schedule file is present.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_lock_files.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-03
"""
import json
from pathlib import Path

import pytest

from scripts.gate_lock_files import LockFileGate, main

PYPROJECT = '[project]\nname = "x"\nversion = "0.1.0"\ndependencies = ["fastapi", "pydantic-settings>=2", "sqlalchemy[asyncio]"]\n' \
            '\n[dependency-groups]\ndev = ["pytest", "ruff"]\n'


def _uv_lock(names: list[str]) -> str:
    return "version = 1\n" + "".join(f'\n[[package]]\nname = "{n}"\nversion = "1.0.0"\n' for n in names)


def _package_json(deps: dict, dev: dict | None = None) -> str:
    return json.dumps({"name": "c", "version": "0.1.0", "dependencies": deps, "devDependencies": dev or {}})


def _package_lock(deps: list[str]) -> str:
    packages = {"": {"name": "c"}, **{f"node_modules/{n}": {"version": "1.0.0"} for n in deps}}
    return json.dumps({"lockfileVersion": 3, "packages": packages})


RENOVATE = json.dumps({"extends": ["config:recommended"], "schedule": ["before 6am on monday"], "timezone": "UTC"})
ALL_PY = ["fastapi", "pydantic-settings", "sqlalchemy", "pytest", "ruff", "starlette"]


def _project(root: Path, **override) -> Path:
    files = {
        "backend/pyproject.toml": PYPROJECT,
        "backend/uv.lock": _uv_lock(ALL_PY),
        "frontend/package.json": _package_json({"next": "15.0.0"}, {"vitest": "2.0.0"}),
        "frontend/package-lock.json": _package_lock(["next", "vitest", "react"]),
        "renovate.json": RENOVATE,
    }
    files.update(override)
    for rel, text in files.items():
        if text is not None:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    return root


class TestGateLockFiles:
    """
    @class TestGateLockFiles
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-03
    In plain words: the tests of the lock file gate.
    """

    def test_complete_project_passes(self, tmp_path):
        """
        @story US-SEC01-023
        In plain words: lock files in step and a schedule file give a pass.
        """
        assert LockFileGate().run(_project(tmp_path)).passed

    @pytest.mark.security
    @pytest.mark.parametrize(("override", "expected"), [
        ({"backend/uv.lock": None}, "uv.lock: missing"),
        ({"frontend/package-lock.json": None}, "package-lock.json: missing"),
        ({"renovate.json": None}, "renovate.json: missing"),
    ])
    def test_tc_sec01_023_s03_missing_file_fails(self, tmp_path, override, expected):
        """
        @tc TC-SEC01-023-S03
        @story US-SEC01-023
        @ac AC-SEC01-023-03
        In plain words: no lock file, or no update schedule file, stops the build and says which.
        """
        root = _project(tmp_path)
        for rel, value in override.items():
            if value is None:
                (root / rel).unlink()
        result = LockFileGate().run(root)
        assert not result.passed and any(expected in f for f in result.findings), result.findings

    @pytest.mark.security
    def test_tc_sec01_023_s03_python_dependency_not_in_lock_fails(self, tmp_path):
        """
        @tc TC-SEC01-023-S03
        @story US-SEC01-023
        @ac AC-SEC01-023-03
        In plain words: a package added to pyproject without running the lock again is caught (also dev group).
        """
        root = _project(tmp_path, **{"backend/uv.lock": _uv_lock(["fastapi", "pydantic-settings", "pytest"])})
        findings = LockFileGate().run(root).findings
        assert any("sqlalchemy" in f for f in findings) and any("ruff" in f for f in findings)

    @pytest.mark.security
    def test_tc_sec01_023_s03_npm_dependency_not_in_lock_fails(self, tmp_path):
        """
        @tc TC-SEC01-023-S03
        @story US-SEC01-023
        @ac AC-SEC01-023-03
        In plain words: a console package missing from package-lock.json is caught.
        """
        root = _project(tmp_path, **{"frontend/package-lock.json": _package_lock(["next"])})
        assert any("vitest" in f for f in LockFileGate().run(root).findings)

    @pytest.mark.security
    @pytest.mark.parametrize("renovate", ["{not json", json.dumps({"extends": ["config:recommended"]}),
                                          json.dumps({"schedule": []})])
    def test_tc_sec01_023_s03_update_file_without_schedule_fails(self, tmp_path, renovate):
        """
        @tc TC-SEC01-023-S03
        @story US-SEC01-023
        @ac AC-SEC01-023-03
        In plain words: a schedule file that is broken or has no schedule does not count.
        """
        result = LockFileGate().run(_project(tmp_path, **{"renovate.json": renovate}))
        assert not result.passed and any("renovate.json" in f for f in result.findings)

    def test_no_dependency_files_fails_closed(self, tmp_path):
        """
        @story US-SEC01-023
        In plain words: a folder with no dependency file at all is a failure, not a silent pass.
        """
        (tmp_path / "renovate.json").write_text(RENOVATE, encoding="utf-8")
        assert not LockFileGate().run(tmp_path).passed

    def test_main_exit_codes(self, tmp_path):
        """
        @story US-SEC01-023
        In plain words: the command line returns 0 for a good project and 1 for a bad one.
        """
        assert main(["gate_lock_files", str(_project(tmp_path / "a"))]) == 0
        assert main(["gate_lock_files", str(tmp_path / "empty")]) == 1
