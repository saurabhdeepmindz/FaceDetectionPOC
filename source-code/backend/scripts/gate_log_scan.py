"""
@file     scripts/gate_log_scan.py
@module   Audit and logging
@description
  Pipeline gate: scans the logs of a test run for keys, tokens, hashes, base64 images and face vectors.
  In plain words: any secret-shaped value in a log file fails the build; findings name file, line and rule only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_log_scan.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-04
"""
import re
import sys
from collections.abc import Iterator
from pathlib import Path

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script from the repo root
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

from scripts.gate_common import GateResult

MAX_BYTES = 20_000_000
RULES = {
    "base64-image": re.compile(r"data:image/[a-z+]+;base64,[A-Za-z0-9+/=]{20,}"),
    "bearer-token": re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/\-=]{20,}"),
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "api-key": re.compile(r"\b[A-Za-z0-9_-]{4,64}\.[A-Za-z0-9_-]{20,}\b"),
    "hash": re.compile(r"\b[0-9a-fA-F]{40,}\b"),
    "base64-blob": re.compile(r"[A-Za-z0-9+/]{100,}={0,2}"),
    "vector": re.compile(r"(?:-?\d+(?:\.\d+)?\s*,?\s+){63,}-?\d+(?:\.\d+)?"),
    "url-with-password": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@]+:[^\s@/$*]{3,}@"),
}


class LogScanGate:
    """
    @class LogScanGate
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-04
    @owasp A09 AC-SEC-PLT-48
    In plain words: scans test-run logs for keys, tokens, hashes, base64 images, 512-value vectors.
    @dependencies GateResult
    Class RTM: US-SEC01-017 | ST-SEC01-017-BE-04 | no contract | A09 AC-SEC-PLT-48
    """

    def run(self, log_folder: str) -> GateResult:
        """
        @method LogScanGate.run
        @story US-SEC01-017
        Scans every file under the folder; a missing folder or an unreadable file fails; any hit fails.
        Findings are `file:line: rule` and never carry the value.
        """
        root = Path(log_folder)
        if not root.exists():
            return GateResult.fail([f"{root}:0: folder-missing"], "log folder not found")
        findings: list[str] = []
        for file in self._files(root):
            findings.extend(self.scan_file(file))
        return GateResult.fail(findings, "secret-shaped value in logs") if findings else GateResult.ok("logs clean")

    def scan_file(self, path: Path) -> list[str]:
        """Scans one file; returns `file:line: rule` for each rule a line matches."""
        try:
            data = path.read_bytes()
        except OSError:
            return [f"{path}:0: unreadable"]
        if len(data) > MAX_BYTES:
            return [f"{path}:0: too-large-to-scan"]
        hits: list[str] = []
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), start=1):
            hits.extend(f"{path}:{number}: {name}" for name, rule in RULES.items() if rule.search(line))
        return hits

    def _files(self, root: Path) -> Iterator[Path]:
        if root.is_file():
            yield root
            return
        for item in sorted(root.iterdir()):
            if item.is_symlink():
                continue
            if item.is_dir():
                yield from self._files(item)
            elif item.is_file():
                yield item


def main(argv: list[str]) -> int:
    result = LogScanGate().run(argv[1] if len(argv) > 1 else "logs")
    for finding in result.findings:
        print(finding)
    print(("PASS: " if result.passed else "FAIL: ") + result.message)
    return result.exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
