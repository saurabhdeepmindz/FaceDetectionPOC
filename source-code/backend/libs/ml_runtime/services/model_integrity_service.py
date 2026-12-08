"""
@file     libs/ml_runtime/services/model_integrity_service.py
@module   Configuration and delivery
@description
  Checks every model file against the SHA-256 in models.manifest.json after fetch and at start-up;
  a changed or unlisted file is refused.
  In plain words: before a model file is used, its fingerprint is compared with the approved one;
  a file that differs, or that nobody approved, is not loaded.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/model_integrity_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-04
"""
import hashlib
import hmac
import json
from pathlib import Path

from libs.ml_runtime.errors.model_integrity_exception import ModelIntegrityException

DEFAULT_MANIFEST = Path(__file__).resolve().parents[3] / "models" / "models.manifest.json"
MODEL_SUFFIXES = {".onnx"}


class ModelIntegrityService:
    """
    @class ModelIntegrityService
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-04
    @owasp A08 AC-SEC-PLT-44
    In plain words: at start-up; a changed file is refused.
    @dependencies models.manifest.json
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-04 | no contract | A08 AC-SEC-PLT-44
    """

    def __init__(self, manifest_path: str | Path = DEFAULT_MANIFEST, models_dir: str | Path | None = None) -> None:
        self._manifest = Path(manifest_path)
        self._dir = Path(models_dir) if models_dir else self._manifest.parent

    def verify_file(self, path) -> None:
        """
        @method ModelIntegrityService.verify_file
        @story US-SEC01-024
        Compares the SHA-256 of the file with models.manifest.json; a changed or unlisted file is
        refused with ModelIntegrityException (after fetch and at start-up).
        """
        expected = self._load().get(Path(path).name)
        if expected is None:
            raise ModelIntegrityException(f"model file is not in the manifest: {Path(path).name}")
        try:
            actual = self._sha256(Path(path))
        except OSError as exc:
            raise ModelIntegrityException(f"model file cannot be read: {Path(path).name}") from exc
        if not hmac.compare_digest(actual, expected):
            raise ModelIntegrityException(f"model file checksum differs from the manifest: {Path(path).name}")

    def verify_all(self) -> list[str]:
        """
        @method ModelIntegrityService.verify_all
        @story US-SEC01-024
        Model checksum checked at fetch and start-up; a changed file is refused. Checks every listed
        file and refuses any model file in the folder that the manifest does not list. Returns the
        names checked; raises ModelIntegrityException on the first failure.
        """
        listed = self._load()
        for name in sorted(listed):
            self.verify_file(self._dir / name)
        unlisted = [p.name for p in self._dir.iterdir() if p.suffix in MODEL_SUFFIXES and p.name not in listed]
        if unlisted:
            raise ModelIntegrityException(f"model file is not in the manifest: {min(unlisted)}")
        return sorted(listed)

    def _load(self) -> dict[str, str]:
        try:
            entries = json.loads(self._manifest.read_text(encoding="utf-8"))["models"]
            return {e["file"]: str(e["sha256"]).lower() for e in entries}
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ModelIntegrityException("model manifest is missing or unreadable") from exc

    @staticmethod
    def _sha256(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for block in iter(lambda: handle.read(1 << 20), b""):
                digest.update(block)
        return digest.hexdigest()
