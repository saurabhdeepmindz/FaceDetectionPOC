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
from prometheus_client import CollectorRegistry, Counter, generate_latest

MAX_LABEL_LENGTH = 64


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

    def exposition(self) -> bytes:
        """
        @method MetricsService.exposition
        @story US-SEC01-019
        The metrics text in the Prometheus format, for the scrape route.
        """
        return generate_latest(self.registry)
