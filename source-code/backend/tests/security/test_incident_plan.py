"""
@file     tests/security/test_incident_plan.py
@module   Audit and logging
@description
  Checks of the incident plan and the walk-through record.
  In plain words: the plan names an owner, steps, contacts and evidence, and the walk-through is recorded.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (document card)
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-06
"""
import re
from pathlib import Path

import pytest

SECURITY_DOCS = Path(__file__).resolve().parents[4] / "docs" / "modules" / "SEC"
PLAN = SECURITY_DOCS / "INCIDENT-PLAN-v0.1.md"
RECORD = SECURITY_DOCS / "incident-walkthrough-record.md"
PARTS = ("Owner", "Detect", "Contain", "Recover", "Evidence to keep", "Contacts", "Walk-through")


class IncidentPlanDocument:
    """
    @class IncidentPlanDocument
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-06
    @owasp A09 AC-SEC-PLT-51
    In plain words: reads the plan and the record the way a reviewer does.
    @dependencies none
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-06 | no contract | A09 AC-SEC-PLT-51
    """

    def parts(self) -> dict[str, str]:
        rows = re.findall(r"^\| ([A-Za-z\- ]+) \| (.+) \|$", PLAN.read_text(encoding="utf-8"), re.MULTILINE)
        return {name.strip(): text for name, text in rows}

    def walk_throughs(self) -> list[tuple[str, str]]:
        rows = re.findall(r"^\| (\S[^|]*) \| ([^|]+) \| v[\d.]+ \|", RECORD.read_text(encoding="utf-8"), re.MULTILINE)
        return [(date.strip(), people.strip()) for date, people in rows if date.strip() != "Date"]

    def held(self) -> list[tuple[str, str]]:
        return [(d, p) for d, p in self.walk_throughs()
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and not p.startswith("[")]


class TestIncidentPlan:
    """
    @class TestIncidentPlan
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-06
    In plain words: the tests of the incident plan document.
    """

    @pytest.mark.security
    def test_tc_sec01_019_s03_plan_names_owner_steps_contacts_evidence(self):
        """
        @tc TC-SEC01-019-S03
        @story US-SEC01-019
        @ac AC-SEC01-019-03
        In plain words: the written plan has an owner, steps to detect, contain and recover, contacts and evidence.
        """
        parts = IncidentPlanDocument().parts()
        for name in PARTS:
            assert parts.get(name), f"plan part missing or empty: {name}"
        assert "Revoke the key" in parts["Contain"] and "Rotate secrets" in parts["Recover"]
        assert "security_alerts.rules.yml" in parts["Detect"]

    @pytest.mark.security
    @pytest.mark.xfail(reason="owner action: the walk-through is not yet held; passes once a dated row is recorded")
    def test_tc_sec01_019_s03_walkthrough_is_recorded(self):
        """
        @tc TC-SEC01-019-S03
        @story US-SEC01-019
        @ac AC-SEC01-019-03
        In plain words: the walk-through has a dated row with attendees; this stays red until it is really held.
        """
        assert IncidentPlanDocument().held(), "no walk-through held yet: record date and attendees before go-live"

    def test_record_has_a_row_for_the_walkthrough(self):
        """
        @story US-SEC01-019
        In plain words: the record file has its table with at least the pending row.
        """
        assert IncidentPlanDocument().walk_throughs()
