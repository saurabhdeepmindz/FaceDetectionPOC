"""
@file     libs/observability/services/test_metrics_service.py
@module   Audit and logging
@description
  Tests of the counters that the alert rules read.
  In plain words: counts failed sign-ins, rejected keys and refusals, and shows the alert rules read counters that exist.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/test_metrics_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-026
@subtask  ST-SEC01-019-BE-01
"""
import re
from pathlib import Path

import pytest

from libs.observability.services.metrics_service import MetricsService

RULES_FILE = Path(__file__).resolve().parents[4] / "deploy" / "monitoring" / "security_alerts.rules.yml"


def _value(service: MetricsService, name: str, labels: dict[str, str]) -> float:
    value = service.registry.get_sample_value(name, labels)
    return 0.0 if value is None else value


class TestMetricsService:
    """
    @class TestMetricsService
    @story US-SEC01-019, US-SEC01-026
    @subtask ST-SEC01-019-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_count_failed_sign_in_adds_one_per_call(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: every failed sign-in moves the counter the alert reads.
        """
        service = MetricsService()
        for _ in range(3):
            service.count_failed_sign_in("tenant")
        service.count_failed_sign_in("platform")
        assert _value(service, "fdapi_failed_sign_in_total", {"role_scope": "tenant"}) == 3
        assert _value(service, "fdapi_failed_sign_in_total", {"role_scope": "platform"}) == 1

    def test_count_key_rejected_counts_by_reason(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a rejected key is counted under its reason.
        """
        service = MetricsService()
        service.count_key_rejected("revoked")
        service.count_key_rejected("revoked")
        assert _value(service, "fdapi_key_rejected_total", {"reason": "revoked"}) == 2

    def test_count_refusal_counts_by_route(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a refusal is counted under its route.
        """
        service = MetricsService()
        service.count_refusal("/v1/verify")
        assert _value(service, "fdapi_refusal_total", {"route": "/v1/verify"}) == 1

    def test_count_audit_chain_broken_moves_counter(self):
        """
        @story US-SEC01-019
        @ac AC-SEC01-019-01
        In plain words: a broken audit chain raises the counter the alert reads.
        """
        service = MetricsService()
        service.count_audit_chain_broken()
        assert _value(service, "fdapi_audit_chain_broken_total", {}) == 1

    def test_label_value_is_cleaned_and_cut(self):
        """
        @story US-SEC01-019
        In plain words: a label with line breaks or a huge size cannot split or flood the metrics text.
        """
        service = MetricsService()
        service.count_refusal("/a\r\nfake_metric 99" + "x" * 500)
        text = service.exposition().decode()
        assert "\r" not in text.replace("\r\n", "")
        assert "\nfake_metric" not in text
        assert max(len(line) for line in text.splitlines()) < 300

    def test_services_do_not_share_counts(self):
        """
        @story US-SEC01-019
        In plain words: two services each keep their own counts (no hidden global state).
        """
        first, second = MetricsService(), MetricsService()
        first.count_refusal("/v1/x")
        assert _value(second, "fdapi_refusal_total", {"route": "/v1/x"}) == 0

    @pytest.mark.security
    def test_tc_sec01_019_s01(self):
        """
        @tc TC-SEC01-019-S01
        @story US-SEC01-019, US-SEC01-026
        @ac AC-SEC01-019-01
        In plain words: repeated failed sign-ins and rejected keys show up in the metrics text, and every metric the
        alert rules read is one that the service really exposes with an owner on the rule.
        """
        service = MetricsService()
        for _ in range(12):
            service.count_failed_sign_in("tenant")
        for _ in range(21):
            service.count_key_rejected("unknown_key")
        service.count_audit_chain_broken()
        text = service.exposition().decode()
        assert 'fdapi_failed_sign_in_total{role_scope="tenant"} 12.0' in text
        assert 'fdapi_key_rejected_total{reason="unknown_key"} 21.0' in text
        rules = RULES_FILE.read_text(encoding="utf-8")
        used = set(re.findall(r"\b(fdapi_[a-z_]+_total)\b", rules))
        assert used, "the alert rules read no fdapi counter"
        for name in used:
            assert f"# TYPE {name}" in text or f"# HELP {name}" in text, f"{name} is not exposed"
        assert "owner:" in rules and "threshold" in rules.lower()


class TestR113Counters:
    """
    @class TestR113Counters
    @story US-API06-012
    @subtask ST-API06-012-BE-02
    In plain words: the roaming, tier and head-turn figures added in R113.
    """

    def _text(self, *calls):
        service = MetricsService()
        for code in calls:
            service.observe_call("identify", "refused", {}, code)
        return service.exposition().decode()

    def test_a_gate_refusal_is_counted_by_code(self):
        """@tc TC-API06-012-J01"""
        text = self._text("ROAMING_TOO_FAR", "ROAMING_TOO_FAR", "FACE_OFF_CENTER")
        assert 'fdapi_roaming_refusals_total{code="ROAMING_TOO_FAR"} 2.0' in text and 'fdapi_roaming_refusals_total{code="FACE_OFF_CENTER"} 1.0' in text

    def test_a_spoof_refusal_carries_its_tier(self):
        """@tc TC-API06-012-J02"""
        text = self._text("SPOOF_DETECTED_PASSIVE_PAD", "STATIC_REPLAY_DETECTED_SPOOF", "IR_FLAT_SURFACE_SPOOF", "SCREEN_GLARE_SPOOF_SUSPECTED")
        assert 'code="SPOOF_DETECTED_PASSIVE_PAD",tier="single"' in text and 'code="IR_FLAT_SURFACE_SPOOF",tier="infrared"' in text and 'code="SCREEN_GLARE_SPOOF_SUSPECTED",tier="burst"' in text

    def test_head_turn_challenges_are_counted_asked_and_failed(self):
        """@tc TC-API06-012-J03"""
        text = self._text("HEAD_TURN_CHALLENGE_REQUIRED", "HEAD_TURN_CHALLENGE_REQUIRED", "HEAD_TURN_CHALLENGE_FAILED")
        assert 'fdapi_head_turn_challenges_total{event="asked"} 2.0' in text and 'fdapi_head_turn_challenges_total{event="failed"} 1.0' in text

    def test_other_codes_add_nothing_and_a_code_never_makes_a_new_event_label(self):
        """@tc TC-API06-012-S01"""
        text = self._text("INVALID_IMAGE", None, "TOO_BLURRY")
        assert "fdapi_roaming_refusals_total{" not in text and "fdapi_head_turn_challenges_total{" not in text and "fdapi_spoof_refusals_total{" not in text
