"""
@file     libs/observability/services/metrics_service.py
@module   Audit and logging
@description
  Security counters read by the alert rules: failed sign-ins, rejected keys, refusals, broken audit chain.
  In plain words: counts security events so that repeated failed sign-ins or unusual key use raise an alert.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/metrics_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-026
@subtask  ST-SEC01-019-BE-01
"""
from collections.abc import Mapping

from prometheus_client import CollectorRegistry, Counter, Histogram, generate_latest

MAX_LABEL_LENGTH = 64
STAGES = ("capture", "decode", "detect", "quality", "live", "embed", "match", "store", "total")  # the stage names a timing may carry; any other is counted as "other"
OUTCOMES = ("enrolled", "matched", "not_matched", "live", "refused", "failed", "ok")
ROAMING_CODES = frozenset({"ROAMING_TOO_FAR", "MULTIPLE_FOREGROUND_FACES", "FACE_OFF_CENTER", "HEAD_TURNED_AWAY", "HEAD_TILTED_AWAY", "HEAD_TILTED_ROLL"})  # R113: the presence-gate refusals
HEAD_TURN_EVENTS = {"HEAD_TURN_CHALLENGE_REQUIRED": "asked", "HEAD_TURN_CHALLENGE_FAILED": "failed"}
SECONDS = (0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0)


def _clean_label(value: object) -> str:
    """Make a label value safe: plain printable text, no line breaks, cut to a fixed size."""
    text = "".join(ch if ch.isprintable() else " " for ch in str(value))
    return text.strip()[:MAX_LABEL_LENGTH] or "unknown"


class MetricsService:
    """
    @class MetricsService
    @story US-SEC01-019, US-SEC01-026
    @subtask ST-SEC01-019-BE-01
    @owasp A09 AC-SEC-PLT-49
    In plain words: counts failed sign-ins, rejected keys, refusals and a broken audit chain.
    @dependencies prometheus-client
    Class RTM: US-SEC01-019, US-SEC01-026 | ST-SEC01-019-BE-01 | no contract | A09 AC-SEC-PLT-49
    """

    def __init__(self, registry: CollectorRegistry | None = None) -> None:
        self.registry = registry if registry is not None else CollectorRegistry()
        self._failed_sign_in = Counter(
            "fdapi_failed_sign_in", "Failed sign-ins by role scope", ["role_scope"], registry=self.registry
        )
        self._key_rejected = Counter(
            "fdapi_key_rejected", "API keys rejected by reason", ["reason"], registry=self.registry
        )
        self._refusal = Counter("fdapi_refusal", "Refusals by route", ["route"], registry=self.registry)
        self._requests = Counter("fdapi_requests", "Requests by route template, method and status class", ["route", "method", "status_class"], registry=self.registry)
        self._request_seconds = Histogram("fdapi_request_seconds", "Request time by route template", ["route"], buckets=SECONDS, registry=self.registry)
        self._stage_seconds = Histogram("fdapi_stage_seconds", "Time of one recognition stage", ["stage"], buckets=SECONDS, registry=self.registry)
        self._calls = Counter("fdapi_calls", "Recognition calls by kind and outcome", ["call", "outcome"], registry=self.registry)
        self._spoof = Counter("fdapi_spoof_refusals", "Spoof refusals by reason code and live-person tier", ["code", "tier"], registry=self.registry)
        self._roaming = Counter("fdapi_roaming_refusals", "Presence-gate refusals by reason code", ["code"], registry=self.registry)
        self._head_turn = Counter("fdapi_head_turn_challenges", "Head-turn challenges asked and failed", ["event"], registry=self.registry)
        self._chain_broken = Counter(
            "fdapi_audit_chain_broken", "Broken audit chain findings", registry=self.registry
        )

    def count_failed_sign_in(self, role_scope: str) -> None:
        """
        @method MetricsService.count_failed_sign_in
        @story US-SEC01-019, US-SEC01-026
        Step 1: increment `fdapi_failed_sign_in_total{role_scope}`; the alert rules read it.
        """
        self._failed_sign_in.labels(role_scope=_clean_label(role_scope)).inc()

    def count_key_rejected(self, reason: str) -> None:
        """
        @method MetricsService.count_key_rejected
        @story US-SEC01-019, US-SEC01-026
        Alert on repeated failed sign-ins or unusual key use: a rejected key is counted by reason.
        """
        self._key_rejected.labels(reason=_clean_label(reason)).inc()

    def count_refusal(self, route: str) -> None:
        """
        @method MetricsService.count_refusal
        @story US-SEC01-019, US-SEC01-026
        A refusal is counted by route.
        """
        self._refusal.labels(route=_clean_label(route)).inc()

    def count_audit_chain_broken(self) -> None:
        """
        @method MetricsService.count_audit_chain_broken
        @story US-SEC01-019, US-SEC01-018
        The nightly audit check raises this counter; any value above 0 alerts.
        """
        self._chain_broken.inc()

    def observe_request(self, route: str | None, method: str, status: int, seconds: float) -> None:
        """
        @method MetricsService.observe_request
        @story US-API06-003
        Counts one request by the route template (never the raw path, so no id or name becomes a label), the method and the status class; an unmatched path is "unmatched".
        """
        template = _clean_label(route) if route else "unmatched"
        self._requests.labels(route=template, method=_clean_label(method).upper(), status_class=f"{int(status) // 100}xx").inc()
        self._request_seconds.labels(route=template).observe(max(0.0, float(seconds)))

    def observe_call(self, call: str, outcome: str, timings_ms: Mapping[str, float], code: str | None = None) -> None:
        """
        @method MetricsService.observe_call
        @story US-API06-003
        Records one finished recognition call: the call kind and outcome, each stage time (milliseconds in, seconds out; names outside the fixed list become "other") and a spoof refusal by its code.
        """
        self._calls.labels(call=_clean_label(call), outcome=outcome if outcome in OUTCOMES else "other").inc()
        for stage, millis in timings_ms.items():
            if isinstance(millis, (int, float)):
                self._stage_seconds.labels(stage=stage if stage in STAGES else "other").observe(max(0.0, float(millis)) / 1000.0)
        if code and "SPOOF" in str(code).upper():
            self._spoof.labels(code=_clean_label(code), tier=self.tier_of(str(code))).inc()
        if code in ROAMING_CODES:
            self._roaming.labels(code=str(code)).inc()
        if code in HEAD_TURN_EVENTS:
            self._head_turn.labels(event=HEAD_TURN_EVENTS[str(code)]).inc()

    @staticmethod
    def tier_of(code: str) -> str:
        """The live-person tier a spoof code belongs to: the single photo, the infrared hook or (every other code) the burst."""
        return {"SPOOF_DETECTED_PASSIVE_PAD": "single", "IR_FLAT_SURFACE_SPOOF": "infrared"}.get(code.upper(), "burst")

    def exposition(self) -> bytes:
        """
        @method MetricsService.exposition
        @story US-SEC01-019
        The metrics text in the Prometheus format, for the scrape route.
        """
        return generate_latest(self.registry)
