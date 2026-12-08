"""
@file     libs/observability/services/test_alert_rules_file.py
@module   Audit and logging
@description
  Supporting test of the alert rules file.
  In plain words: every alert rule has an owner, a mail target and a number to compare with.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (config file card)
@lld-synced v0.1
@status   built
@story    US-SEC01-019
@subtask  ST-SEC01-019-BE-04
"""
from pathlib import Path

import yaml

RULES_FILE = Path(__file__).resolve().parents[4] / "deploy" / "monitoring" / "security_alerts.rules.yml"


def _rules() -> list[dict]:
    data = yaml.safe_load(RULES_FILE.read_text(encoding="utf-8"))
    return [rule for group in data["groups"] for rule in group["rules"]]


class TestAlertRulesFile:
    """
    @class TestAlertRulesFile
    @story US-SEC01-019
    @subtask ST-SEC01-019-BE-04
    In plain words: reads the rules file the way the alert system does.
    """

    def test_file_has_the_three_alert_kinds(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: failed sign-ins, unusual key use and a broken audit chain each have a rule.
        """
        exprs = " ".join(rule["expr"] for rule in _rules())
        for name in ("fdapi_failed_sign_in_total", "fdapi_key_rejected_total", "fdapi_audit_chain_broken_total"):
            assert name in exprs

    def test_every_rule_names_owner_mail_and_threshold(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: no rule is without an owner, a mail target or a number.
        """
        rules = _rules()
        assert rules
        for rule in rules:
            assert rule["labels"]["owner"]
            assert rule["labels"]["mail_to"] == "operations-list"
            assert ">" in rule["expr"]

    def test_unusual_key_use_starts_at_twenty_in_five_minutes(self):
        """
        @story US-SEC01-019
        In plain words: the key rule uses the DR-18 number, 20 in 5 minutes.
        """
        rule = next(r for r in _rules() if r["alert"] == "UnusualKeyUse")
        assert "[5m]" in rule["expr"] and "> 20" in rule["expr"]
