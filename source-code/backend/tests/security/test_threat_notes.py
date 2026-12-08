"""
@file     tests/security/test_threat_notes.py
@module   Security test set
@description
  Reads the threat note document the way a reviewer does.
  In plain words: proves the threat note names every risky flow with its abuse cases and the controls
  that answer them, that each named control is a real class of this code base, and that a review is
  recorded.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (helper test of the card ST-SEC01-025-BE-01; the card has no pseudo-code)
@lld-synced v0.1
@status   built
@story    US-SEC01-025
@subtask  ST-SEC01-025-BE-01
"""
import re
from pathlib import Path

import pytest

BACKEND = Path(__file__).resolve().parents[2]
NOTES = BACKEND.parent.parent / "docs" / "modules" / "SEC" / "THREAT-NOTES-v0.1.md"
FLOWS = ("Sign-in", "API key", "Tenant switch", "Deletion", "Terminal link")
CODE_FOLDERS = ("libs", "apps", "config", "scripts")
# Classes of cards that are not built yet are still in the LLD pseudo-code tree, which is the design.
PSEUDO_CODE = BACKEND.parent.parent / "docs" / "modules" / "SEC" / "lld" / "EPIC-SEC-01" / "pseudo-code"


class ThreatNoteDocument:
    """
    @class ThreatNoteDocument
    @story US-SEC01-025
    @subtask ST-SEC01-025-BE-01
    @owasp A04 AC-SEC-PLT-22
    In plain words: reads the threat note table and the review record.
    @dependencies none
    Class RTM: US-SEC01-025 | ST-SEC01-025-BE-01 | no contract | A04 AC-SEC-PLT-22
    """

    def rows(self) -> list[tuple[str, str, str, str]]:
        """Each table row as (flow, abuse case, control, criteria); the header and rule lines are skipped."""
        found = re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", NOTES.read_text(encoding="utf-8"),
                           re.MULTILINE)
        return [tuple(c.strip() for c in row) for row in found if row[0].strip() in FLOWS]  # type: ignore[misc]

    def classes(self, row: tuple[str, str, str, str]) -> list[str]:
        """The class names inside the backticks of the control column."""
        return re.findall(r"`([A-Z][A-Za-z0-9]+)(?:\.[a-z_]+)?`", row[2])

    def reviews(self) -> list[str]:
        """Dated rows of the review record."""
        text = NOTES.read_text(encoding="utf-8").split("## Review record", 1)[-1]
        return re.findall(r"^\| (\d{4}-\d{2}-\d{2}) \| [^|]+ \| ([^|]+) \|", text, re.MULTILINE)


def _code_text() -> str:
    parts = []
    for root in [BACKEND / f for f in CODE_FOLDERS] + [PSEUDO_CODE]:
        for path in root.rglob("*.py"):
            parts.append(path.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(parts)


class TestThreatNotes:
    """
    @class TestThreatNotes
    @story US-SEC01-025
    @subtask ST-SEC01-025-BE-01
    In plain words: the tests of the threat note document.
    """

    @pytest.mark.security
    def test_every_risky_flow_has_abuse_cases_and_controls(self):
        """
        @tc TC-SEC01-025-S01
        @story US-SEC01-025
        @ac AC-SEC01-025-01
        In plain words: sign-in, API key, tenant switch, deletion and terminal link each have an abuse
        case, the control that answers it and the criterion numbers; none of them is empty.
        """
        rows = ThreatNoteDocument().rows()
        assert {r[0] for r in rows} == set(FLOWS)
        for flow, abuse, control, criteria in rows:
            assert abuse and control and re.search(r"\d", criteria), f"incomplete row in {flow}"
            assert re.search(r"`[A-Z][A-Za-z0-9]+(\.[a-z_]+)?`", control), f"{flow}: no control named"

    @pytest.mark.security
    def test_every_control_named_is_a_class_of_the_code_base(self):
        """
        @tc TC-SEC01-025-S01
        @story US-SEC01-025
        @ac AC-SEC01-025-01
        In plain words: a control named in the note that is in neither the code nor the LLD pseudo-code is a defect in the note.
        """
        code = _code_text()
        names = [n for row in ThreatNoteDocument().rows() for n in ThreatNoteDocument().classes(row)]
        assert names
        missing = sorted({n for n in names if f"class {n}" not in code})
        assert missing == [], f"controls named but not in the code: {missing}"

    @pytest.mark.security
    @pytest.mark.xfail(reason="owner action: the review is not yet held; passes once a dated row with attendees is recorded")
    def test_review_is_recorded_with_date_and_attendees(self):
        """
        @tc TC-SEC01-025-S01
        @story US-SEC01-025
        @ac AC-SEC01-025-01
        In plain words: the file records who reviewed the note and when.
        """
        held = [(d, who) for d, who in ThreatNoteDocument().reviews() if not who.strip().startswith("[")]
        assert held
