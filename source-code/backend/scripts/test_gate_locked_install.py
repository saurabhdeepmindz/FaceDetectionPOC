"""
@file     scripts/test_gate_locked_install.py
@module   Configuration and delivery
@description
  Tests of the locked install gate.
  In plain words: plants lock files in a temporary folder and checks that a package from another source,
  a package without a hash, or an install that stops on a mismatch fails the build.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_locked_install.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-01
"""
import json
from pathlib import Path

import pytest

from scripts.gate_locked_install import LockedInstallGate

GOOD_UV = """
[[package]]
name = "app"
version = "0.1.0"
source = { virtual = "." }

[[package]]
name = "fastapi"
version = "1.0.0"
source = { registry = "https://pypi.org/simple" }
wheels = [{ url = "https://files.example/fastapi.whl", hash = "sha256:aaaa" }]
"""
BAD_SOURCE_UV = GOOD_UV + """
[[package]]
name = "evil"
version = "1.0.0"
source = { registry = "https://evil.example/simple" }
wheels = [{ url = "https://evil.example/evil.whl", hash = "sha256:bbbb" }]
"""
NO_HASH_UV = GOOD_UV + """
[[package]]
name = "nohash"
version = "1.0.0"
source = { registry = "https://pypi.org/simple" }
wheels = [{ url = "https://files.example/nohash.whl" }]
"""


def _plant(tmp_path: Path, uv: str, npm: dict | None = None) -> tuple[Path, Path]:
    back, front = tmp_path / "backend", tmp_path / "frontend"
    back.mkdir(parents=True)
    front.mkdir(parents=True)
    (back / "uv.lock").write_text(uv, encoding="utf-8")
    if npm is not None:
        (front / "package.json").write_text("{}", encoding="utf-8")
        (front / "package-lock.json").write_text(json.dumps(npm), encoding="utf-8")
    return back, front


def _gate(tmp_path, uv, npm=None, code=0):
    calls: list[str] = []

    def runner(step: str, cwd: Path) -> int:
        calls.append(step)
        return code
    back, front = _plant(tmp_path, uv, npm)
    return LockedInstallGate(back, front, runner), calls


GOOD_NPM = {"packages": {"": {}, "node_modules/a": {
    "resolved": "https://registry.npmjs.org/a/-/a-1.0.0.tgz", "integrity": "sha512-xx"}}}


class TestGateLockedInstall:
    """
    @class TestGateLockedInstall
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_024_s01(self, tmp_path):
        """
        @tc TC-SEC01-024-S01
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: a package from outside the approved registry, a package without a hash, or an
        install that stops on a hash mismatch fails the build; a clean lock installs strictly from lock files.
        """
        gate, calls = _gate(tmp_path / "a", BAD_SOURCE_UV, GOOD_NPM)
        assert any("evil is not from the approved registry" in f for f in gate.run())
        assert calls == []
        gate, calls = _gate(tmp_path / "b", NO_HASH_UV, GOOD_NPM)
        assert any("nohash has no sha256 hash" in f for f in gate.run())
        gate, calls = _gate(tmp_path / "c", GOOD_UV, GOOD_NPM, code=1)
        assert any("hash mismatch" in f for f in gate.run())
        gate, calls = _gate(tmp_path / "d", GOOD_UV, GOOD_NPM)
        assert gate.run() == []
        assert calls == ["uv-sync", "npm-ci"]

    def test_console_lock_checked(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: the console lock file is held to the same rule: approved source and integrity value.
        """
        foreign = {"packages": {"node_modules/b": {"resolved": "https://evil.example/b.tgz", "integrity": "x"}}}
        assert any("not from the approved" in f for f in _gate(tmp_path / "a", GOOD_UV, foreign)[0].run())
        nohash = {"packages": {"node_modules/c": {"resolved": "https://registry.npmjs.org/c.tgz"}}}
        assert any("no integrity" in f for f in _gate(tmp_path / "b", GOOD_UV, nohash)[0].run())

    def test_missing_lock_fails_and_no_console_is_skipped(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: a missing back-end lock file fails the build; with no console project only the back end runs.
        """
        back = tmp_path / "x"
        back.mkdir()
        assert LockedInstallGate(back, tmp_path / "none", lambda c, d: 0).run() == ["locked-install: uv.lock is missing"]
        gate, calls = _gate(tmp_path / "y", GOOD_UV)
        assert gate.run() == [] and calls == ["uv-sync"]
