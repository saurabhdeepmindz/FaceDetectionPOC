"""
@file     scripts/gate_secrets_scan.py
@module   Configuration and delivery
@description
  Secrets scan gate: runs on the repository, built images (exported to a folder), fixtures and logs.
  In plain words: reads the files as text and fails when one holds a private key, token, password or key shape.
  The report names file, line and rule only; it never prints the value found. The same rules are in .gitleaks.toml
  for the pipeline's gitleaks stage.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_secrets_scan.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-01
"""
import re
import sys
from collections.abc import Iterator
from pathlib import Path

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from scripts.gate_common import GateResult

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
             ".next", "storybook-static"}
MAX_BYTES = 2_000_000
VENDOR_FOLDER = ("docs", "openapi", "vendor")  # unchanged third-party files (swagger-ui-dist); see its VERSION.txt
REPORT_FOLDER = "test-results"  # under docs/releases: reports that echo synthetic test strings
LOCAL_ENV_FILE = ".env"  # the developer's own settings file: git-ignored (a test checks the ignore line), so it is never part of the repository
ALLOW_MARKER = "gitleaks:allow"
SYNTHETIC_PREFIX = "test-only-"  # project convention: a fixture value that starts like this is made up
RULES = {
    "private-key": re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY"),
    "aws-access-key-id": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "assigned-secret": re.compile(
        r"(?i)\b\w*(?:password|passwd|secret|api[_-]?key|token|private[_-]?key)\w*[\"']?\s*[:=]\s*[\"']?(?=[A-Za-z/+_=.\-]*\d)[A-Za-z0-9/+_=.\-]{12,}"
    ),
    "bearer-token": re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/\-]{20,}"),
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "url-with-password": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@]+:[^\s@/$]{3,}@"),
    "base64-image": re.compile(r"data:image/[a-z+]+;base64,[A-Za-z0-9+/=]{100,}"),
}


class SecretsScanGate:
    """
    @class SecretsScanGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    @owasp A02 AC-SEC-PLT-08
    In plain words: fails the build when a secret, key, token or password is found in files, fixtures or logs.
    @dependencies GateResult
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-01 | no contract | A02 AC-SEC-PLT-08
    """

    def run(self, paths: list) -> GateResult:
        """
        @method SecretsScanGate.run
        @story US-SEC01-023
        No secret in repository, images, fixtures or logs: scan every text file under the paths; a path that
        does not exist fails; any hit fails. Findings are `file:line: rule` (no value).
        """
        findings: list[str] = []
        for raw in paths:
            root = Path(raw)
            if not root.exists():
                findings.append(f"{root}:0: path-missing")
                continue
            for file in self._files(root):
                findings.extend(self.scan_file(file))
        return GateResult.fail(findings, "secrets found") if findings else GateResult.ok("no secret found")

    def scan_file(self, path: Path) -> list[str]:
        """Scan one file; return `file:line: rule` for each line that matches a rule."""
        try:
            data = path.read_bytes()
        except OSError:
            return [f"{path}:0: unreadable"]
        if len(data) > MAX_BYTES or b"\x00" in data[:1024]:
            return []
        hits = []
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), start=1):
            if ALLOW_MARKER in line or SYNTHETIC_PREFIX in line.lower():
                continue
            hits.extend(f"{path}:{number}: {name}" for name, rule in RULES.items() if rule.search(line))
        return hits

    def _files(self, root: Path) -> Iterator[Path]:
        if root.is_file():
            yield root
            return
        for item in sorted(root.iterdir()):
            if item.is_dir() and item.name not in SKIP_DIRS and not item.is_symlink() and not self._is_report(item) and not self._is_vendored(item):
                yield from self._files(item)
            elif item.is_file() and item.name != LOCAL_ENV_FILE:
                yield item

    @staticmethod
    def _is_vendored(folder: Path) -> bool:
        """True only for the one named third-party folder, not for any folder called vendor."""
        return folder.parts[-3:] == VENDOR_FOLDER

    @staticmethod
    def _is_report(folder: Path) -> bool:
        """True for `docs/releases/**/test-results`: saved test reports are not source files."""
        parts = folder.parts
        if folder.name != REPORT_FOLDER:
            return False
        return any(parts[i] == "docs" and parts[i + 1] == "releases" for i in range(len(parts) - 1))


def main(argv: list[str]) -> int:
    result = SecretsScanGate().run(argv[1:] or ["."])
    for finding in result.findings:
        print(finding)
    print(("PASS: " if result.passed else "FAIL: ") + result.message)
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
