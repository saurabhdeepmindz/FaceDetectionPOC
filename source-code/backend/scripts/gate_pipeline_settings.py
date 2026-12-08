"""
@file     scripts/gate_pipeline_settings.py
@module   Configuration and delivery
@description
  Main line protected, change author is not the only releaser, runners isolated, secrets in the secret service.
  In plain words: reads the exported pipeline settings and fails unless the main line is protected and
  reviewed, nobody can release their own change alone, build runners are isolated and secrets are not
  kept in the repository.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_pipeline_settings.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-02
"""
import json
import sys
from pathlib import Path

DEFAULT_EXPORT = Path(__file__).resolve().parents[3] / "docs" / "modules" / "SEC" / "evidence" / "pipeline-settings.json"
SECRET_STORE = "secret-service"

# (section, key, required value, finding text)
RULES = [
    ("main_line", "protected", True, "main line is not protected"),
    ("main_line", "force_push_allowed", False, "force push is allowed on the main line"),
    ("main_line", "review_required", True, "review is not required before merge"),
    ("main_line", "author_can_release_alone", False, "the change author can release alone"),
    ("runners", "isolated", True, "build runners are not isolated"),
    ("secrets", "held_in_repository", False, "pipeline secrets are held in the repository"),
]


class PipelineSettingsGate:
    """
    @class PipelineSettingsGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-02
    @owasp A06 AC-SEC-PLT-35
    @owasp A08 AC-SEC-PLT-35
    In plain words: main line protected, change author is not the only releaser, runners isolated, secrets in the secret service.
    @dependencies pipeline-settings.json
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-02 | no contract | A06 AC-SEC-PLT-35; A08 AC-SEC-PLT-35
    """

    def verify(self, settings_export) -> list[str]:
        """
        @method PipelineSettingsGate.verify
        @story US-SEC01-024
        Fails unless the export shows: main line protected, review required, the change author cannot be
        the only releaser, runners isolated, secrets in the secret service (uses pipeline-settings.json).
        A missing key counts as a failure. Returns the findings; an empty list means the gate passes.
        """
        if not isinstance(settings_export, dict):
            return ["pipeline-settings: the export is not readable"]
        found = []
        for section, key, wanted, text in RULES:
            value = (settings_export.get(section) or {}).get(key)
            if value is not wanted:
                found.append(f"pipeline-settings: {text}")
        found.extend(self._check_extras(settings_export))
        return found

    def _check_extras(self, export: dict) -> list[str]:
        found = []
        approvals = (export.get("main_line") or {}).get("required_approvals")
        if not isinstance(approvals, int) or isinstance(approvals, bool) or approvals < 1:
            found.append("pipeline-settings: at least one approval is not required")
        if (export.get("secrets") or {}).get("store") != SECRET_STORE:
            found.append("pipeline-settings: pipeline secrets are not in the secret service")
        return found


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else DEFAULT_EXPORT
    try:
        export = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        export = None
    findings = PipelineSettingsGate().verify(export)
    for line in findings:
        print(line)
    print("Pipeline settings gate: FAIL" if findings else "Pipeline settings gate: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
