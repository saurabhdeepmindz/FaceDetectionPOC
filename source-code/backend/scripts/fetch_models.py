"""
@file     scripts/fetch_models.py
@module   Configuration and delivery
@description
  Fetches the approved model files at build time: fixed arguments, no shell, the approved address from
  the environment, and a fingerprint check of each file before it is kept.
  In plain words: downloads each model file listed in the manifest from the one approved https address
  into a scratch folder, checks its fingerprint, and only then moves it to the models folder.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/fetch_models.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-05
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path
from urllib.parse import urlsplit

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from libs.ml_runtime import MODEL_SUFFIXES, ModelIntegrityException, ModelIntegrityService

BASE_URL_SETTING = "MODEL_FETCH_BASE_URL"
DEFAULT_MANIFEST = Path(__file__).resolve().parents[1] / "models" / "models.manifest.json"
Fetcher = Callable[[str, Path], None]


def download(url: str, dest: Path) -> None:
    """Fetches one file with fixed arguments (no shell), https only, no redirect to another scheme."""
    subprocess.run(["curl", "--fail", "--silent", "--show-error", "--proto", "=https", "--proto-redir", "=https",
                    "--max-time", "600", "--output", str(dest), "--url", url], check=True, shell=False, timeout=660)


def _address_problem(base_url: str) -> str | None:
    parts = urlsplit(base_url or "")
    if parts.scheme != "https" or not parts.hostname:
        return f"model-fetch: the approved address must be an https address (setting {BASE_URL_SETTING})"
    if parts.username or parts.password or parts.query or parts.fragment:
        return "model-fetch: the approved address must not hold a user, a password or a query"
    return None


def _name_problem(name: object) -> str | None:
    text = str(name)
    if not text or text != Path(text.replace("\\", "/")).name or Path(text).suffix not in MODEL_SUFFIXES:
        return "model-fetch: a manifest name is not a plain model file name; it was not fetched"
    return None


class ModelFetchScript:
    """
    @class ModelFetchScript
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-05
    @owasp A08 AC-SEC-PLT-34
    In plain words: fixed arguments, no shell, approved address from settings, hash check after fetch.
    @dependencies ModelIntegrityService
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-05 | no contract | A08 AC-SEC-PLT-34
    """

    def __init__(self, manifest: Path, models_dir: Path, base_url: str, fetcher: Fetcher | None = None) -> None:
        self._manifest = Path(manifest)
        self._models_dir = Path(models_dir)
        self._base_url = (base_url or "").rstrip("/")
        self._fetch = fetcher or download
        self._integrity = ModelIntegrityService(self._manifest, self._models_dir)

    def run(self) -> list[str]:
        """
        @method ModelFetchScript.run
        @story US-SEC01-024
        Fetches each listed file into a scratch folder, runs `verify_file` on it and only then moves it
        into the models folder. Returns the findings; an empty list means every file is fetched and good.
        """
        problem = _address_problem(self._base_url)
        if problem:
            return [problem]
        try:
            names = [e["file"] for e in json.loads(self._manifest.read_text(encoding="utf-8"))["models"]]
        except (OSError, ValueError, KeyError, TypeError):
            return ["model-fetch: the model manifest is missing or unreadable"]
        findings: list[str] = []
        with tempfile.TemporaryDirectory(prefix="fdapi-models-") as scratch:
            for name in names:
                found = self._one(name, Path(scratch))
                if found:
                    findings.append(found)
        return findings

    def _one(self, name: object, scratch: Path) -> str | None:
        problem = _name_problem(name)
        if problem:
            return problem
        staged = scratch / str(name)
        try:
            self._fetch(f"{self._base_url}/{name}", staged)
        except (OSError, subprocess.SubprocessError):
            return f"model-fetch: {name}: the download failed"
        try:
            self._integrity.verify_file(staged)
        except ModelIntegrityException as exc:
            return f"model-fetch: {exc}"
        self._models_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(staged), str(self._models_dir / str(name)))
        return None


def main(argv: list[str]) -> int:
    base_url = os.environ.get(BASE_URL_SETTING, "")
    manifest = Path(argv[1]) if len(argv) > 1 else DEFAULT_MANIFEST
    if not base_url:
        print(f"model-fetch: FAIL: the setting {BASE_URL_SETTING} is not set")
        return 1
    findings = ModelFetchScript(manifest, manifest.parent, base_url).run()
    for line in findings:
        print(line)
    print("Model fetch: FAIL" if findings else "Model fetch: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
