"""
@file     tests/security/test_alert_rules.py
@module   Audit and logging
@description
  every alert rule names an owner and a threshold; the real rules file is checked.
  In plain words: every alert rule names an owner and a threshold; the real rules file is checked.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_alert_rules.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-05
"""
from pathlib import Path

import yaml

RULES_PATH = Path(__file__).resolve().parents[3] / "deploy" / "monitoring" / "security_alerts.rules.yml"
REQUIRED_LABELS = ("owner", "mail_to")


class AlertRulesCheck:
    """
    @class AlertRulesCheck
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    @owasp A09 AC-SEC-PLT-49
    In plain words: reads the alert rules file and lists every rule that has no owner or no threshold.
    @dependencies none
    Class RTM: US-SEC01-019 | ST-SEC01-019-BE-05 | no contract | A09 AC-SEC-PLT-49
    """

    def verify(self, rules_path: Path) -> list[str]:
        """
        @method AlertRulesCheck.verify
        @story US-SEC01-019
        Returns the problems found (empty when every rule has an owner, a mail target and a threshold).
        """
        data = yaml.safe_load(Path(rules_path).read_text(encoding="utf-8")) or {}
        rules = [rule for group in data.get("groups", []) for rule in group.get("rules", [])]
        if not rules:
            return ["no alert rule found"]
        problems: list[str] = []
        for rule in rules:
            name = str(rule.get("alert", "<unnamed>"))
            labels = rule.get("labels") or {}
            problems += [f"{name}: label {label} missing" for label in REQUIRED_LABELS if not labels.get(label)]
            if not self._has_threshold(str(rule.get("expr", ""))):
                problems.append(f"{name}: expression has no threshold")
        return problems

    @staticmethod
    def _has_threshold(expr: str) -> bool:
        """A threshold is a comparison against a number at the end of the expression."""
        tail = expr.strip().split()
        return len(tail) >= 3 and tail[-2] in (">", ">=", "<", "<=", "==") and tail[-1].replace(".", "", 1).isdigit()


def _write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "rules.yml"
    path.write_text(text, encoding="utf-8")
    return path


GOOD_RULE = """
groups:
  - name: g
    rules:
      - alert: A
        expr: sum(increase(x_total[5m])) > 30
        labels: {owner: devops-engineer, mail_to: operations-list}
"""


class TestAlertRules:
    """
    @class TestAlertRules
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-05
    In plain words: the alert rules of the project all name an owner and a threshold.
    """

    def test_every_alert_rule_has_owner_and_threshold(self):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: the real rules file has an owner, a mail target and a threshold on every rule.
        """
        assert AlertRulesCheck().verify(RULES_PATH) == []

    def test_rule_without_owner_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a rule that names no owner is found by the check.
        """
        path = _write(tmp_path, GOOD_RULE.replace("owner: devops-engineer, ", ""))
        assert AlertRulesCheck().verify(path) == ["A: label owner missing"]

    def test_rule_without_threshold_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a rule that only counts and never compares to a number is found by the check.
        """
        path = _write(tmp_path, GOOD_RULE.replace(" > 30", ""))
        assert AlertRulesCheck().verify(path) == ["A: expression has no threshold"]

    def test_empty_rules_file_is_reported(self, tmp_path):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a rules file with no rule at all fails the check.
        """
        assert AlertRulesCheck().verify(_write(tmp_path, "groups: []\n")) == ["no alert rule found"]
