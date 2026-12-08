"""
@file     tests/security/test_auth_audit.py
@module   Audit
@description
  Security cases of the sign-in audit and its alert rule.
  In plain words: the rule file names its threshold, owner and counter; failed sign-ins are counted by the counter the rule reads.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-07
@contract -
"""
import asyncio
from pathlib import Path

import yaml

from libs.accounts.services.auth_audit_service import AuthAuditService
from libs.audit import InMemoryAuditWriter
from libs.observability import MetricsService

RULES = Path(__file__).resolve().parents[3] / "deploy" / "monitoring" / "failed_sign_in_alert.rules.yml"


class TestAuthAudit:
    def test_alert_fires_over_threshold(self):
        """@tc TC-LGN01-006-S02"""
        rule = yaml.safe_load(RULES.read_text(encoding="utf-8"))["groups"][0]["rules"][0]
        assert "fdapi_failed_sign_in_total" in rule["expr"] and "> 10" in rule["expr"] and "[5m]" in rule["expr"]
        assert rule["labels"]["owner"] and rule["labels"]["mail_to"] and rule["annotations"]["runbook"]

    def test_failed_sign_ins_feed_the_counter_of_the_rule(self):
        """@tc TC-LGN01-006-S02"""
        metrics = MetricsService()
        svc = AuthAuditService(InMemoryAuditWriter(), metrics)
        for _ in range(3):
            asyncio.run(svc.record_sign_in(None, None, False, role_scope="tenant_admin"))
        assert b'fdapi_failed_sign_in_total{role_scope="tenant_admin"} 3.0' in metrics.exposition()

    def test_no_secret_in_audit_details(self):
        """@tc TC-LGN01-006-S01"""
        writer = InMemoryAuditWriter()
        svc = AuthAuditService(writer)
        asyncio.run(svc._write(__import__("libs.accounts.enums.auth_event_enum", fromlist=["x"]).AuthEvent.SIGN_IN_OK, "sign_in", None, None, "ok", {"password": "x", "code": "1"}))
        assert "password" not in str(writer.entries) and "'code'" not in str(writer.entries)
