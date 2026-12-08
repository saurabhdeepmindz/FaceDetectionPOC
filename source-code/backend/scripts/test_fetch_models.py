"""
@file     scripts/test_fetch_models.py
@module   Configuration and delivery
@description
  Tests of the model fetch script.
  In plain words: checks that a model file is fetched only from the approved https address, that the
  fingerprint is checked before the file is kept, and that a changed file never reaches the models folder.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_fetch_models.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-05
"""
import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from scripts import fetch_models
from scripts.fetch_models import ModelFetchScript

BASE = "https://models.example.test/approved"
GOOD = b"synthetic-model-bytes"


def _plant(tmp_path: Path, names=("face.onnx",)) -> tuple[Path, Path]:
    models = tmp_path / "models"
    models.mkdir()
    entries = [{"file": n, "sha256": hashlib.sha256(GOOD).hexdigest()} for n in names]
    manifest = models / "models.manifest.json"
    manifest.write_text(json.dumps({"models": entries}), encoding="utf-8")
    return manifest, models


class _Fetcher:
    """Stand-in download: writes the given bytes and remembers the addresses it was asked for."""

    def __init__(self, payload: bytes = GOOD, fail: bool = False) -> None:
        self.payload = payload
        self.fail = fail
        self.urls: list[str] = []

    def __call__(self, url: str, dest: Path) -> None:
        self.urls.append(url)
        if self.fail:
            raise OSError("synthetic download failure at internal-host.example")
        dest.write_bytes(self.payload)


class TestFetchModels:
    """
    @class TestFetchModels
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-05
    In plain words: the tests of the model fetch script.
    """

    def test_good_file_is_fetched_checked_and_kept(self, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: a file whose fingerprint matches the manifest lands in the models folder.
        """
        manifest, models = _plant(tmp_path)
        fetcher = _Fetcher()
        assert ModelFetchScript(manifest, models, BASE, fetcher).run() == []
        assert (models / "face.onnx").read_bytes() == GOOD
        assert fetcher.urls == [f"{BASE}/face.onnx"]

    @pytest.mark.security
    def test_tc_sec01_024_s01(self, tmp_path):
        """
        @tc TC-SEC01-024-S01
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: a fetched file whose bytes differ from the approved fingerprint is refused and
        is never left in the models folder; a failed download is a refusal that names no internal detail.
        """
        manifest, models = _plant(tmp_path)
        findings = ModelFetchScript(manifest, models, BASE, _Fetcher(payload=b"tampered")).run()
        assert findings and "differs" in findings[0]
        assert not (models / "face.onnx").exists()
        assert list(models.glob("*.onnx")) == []
        findings = ModelFetchScript(manifest, models, BASE, _Fetcher(fail=True)).run()
        assert findings and "internal-host" not in " ".join(findings)
        assert not (models / "face.onnx").exists()

    @pytest.mark.security
    @pytest.mark.parametrize("base", [
        "http://models.example.test/a", "ftp://models.example.test/a", "https://user:pw@models.example.test/a",
        "https:///nohost", "", "models.example.test/a",
    ])
    def test_only_an_approved_https_address_is_used(self, tmp_path, base):
        """
        @tc TC-SEC01-024-S01
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: a plain http address, another scheme, an address with a password in it, or no
        address at all is refused before any download starts.
        """
        manifest, models = _plant(tmp_path)
        fetcher = _Fetcher()
        findings = ModelFetchScript(manifest, models, base, fetcher).run()
        assert findings and fetcher.urls == []

    @pytest.mark.security
    @pytest.mark.parametrize("name", ["../evil.onnx", "sub/dir.onnx", r"..\evil.onnx", "face.exe", ""])
    def test_a_file_name_that_leaves_the_folder_is_refused(self, tmp_path, name):
        """
        @tc TC-SEC01-024-S01
        @story US-SEC01-024
        In plain words: a manifest name with a path or a wrong type is never fetched or written.
        """
        manifest, models = _plant(tmp_path, names=(name,))
        fetcher = _Fetcher()
        assert ModelFetchScript(manifest, models, BASE, fetcher).run()
        assert fetcher.urls == []
        assert list(tmp_path.rglob("evil*")) == []

    def test_download_uses_fixed_arguments_and_no_shell(self, monkeypatch, tmp_path):
        """
        @tc -
        @story US-SEC01-024
        @ac AC-SEC01-024-01
        In plain words: the real download is a fixed argument list, https only, with no shell.
        """
        seen = {}

        def fake_run(args, **kwargs):
            seen["args"], seen["kwargs"] = args, kwargs
            return subprocess.CompletedProcess(args, 0)

        monkeypatch.setattr(fetch_models.subprocess, "run", fake_run)
        fetch_models.download(f"{BASE}/face.onnx", tmp_path / "face.onnx")
        assert isinstance(seen["args"], list) and seen["args"][0] == "curl"
        assert "--proto" in seen["args"] and "=https" in seen["args"]
        assert not seen["kwargs"].get("shell", False)
        assert seen["kwargs"].get("timeout")

    def test_main_reads_the_address_from_the_environment(self, monkeypatch, tmp_path, capsys):
        """
        @tc -
        @story US-SEC01-024
        In plain words: no approved address in the environment is a clear failure, exit code 1.
        """
        monkeypatch.delenv("MODEL_FETCH_BASE_URL", raising=False)
        assert fetch_models.main(["fetch_models.py"]) == 1
        assert "MODEL_FETCH_BASE_URL" in capsys.readouterr().out
