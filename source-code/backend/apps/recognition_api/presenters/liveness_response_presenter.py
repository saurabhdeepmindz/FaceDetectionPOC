"""
@file     apps/recognition_api/presenters/liveness_response_presenter.py
@module   Device API: live person
@description
  Shapes the reply of the standalone live-person call; full signals only for an administrator-scope key.
  In plain words: a device key gets verdict, tier, score band and reason; nothing about any employee.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/presenters/liveness_response_presenter.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-05
@contract C-API03-01
@owasp   A02 AC-SEC-API-03-16
"""

from collections.abc import Sequence

from apps.recognition_api.presenters.base_presenter import BasePresenter
from apps.recognition_api.schemas.liveness.liveness_response_schema import LivenessResponse
from libs.liveness import LivenessVerdict

ADMIN_SCOPE = "admin"
LOW_BELOW, HIGH_FROM = 0.58, 0.78  # score bands (the bands are working values; see HLD Appendix E)


class LivenessResponsePresenter(BasePresenter):
    """
    @class LivenessResponsePresenter
    @story US-API03-001
    @subtask ST-API03-001-BE-05
    @contract C-API03-01
    @owasp A02 AC-SEC-API-03-16
    In plain words: `present(verdict, request_id, key_scopes)` returns the reply dict; the score is shown as a band, not a number.
    @dependencies BasePresenter, LivenessResponse
    Class RTM: US-API03-001 | ST-API03-001-BE-05 | C-API03-01 | A02 AC-SEC-API-03-16
    """

    def present(self, verdict: LivenessVerdict, request_id: str, key_scopes: Sequence[str] = ()) -> dict:  # type: ignore[override]
        """
        @method LivenessResponsePresenter.present
        @story US-API03-001
        """
        band = "low" if verdict.score < LOW_BELOW else "borderline" if verdict.score < HIGH_FROM else "high"
        body = LivenessResponse.from_verdict(verdict, request_id, band, self.visible_signals(verdict, key_scopes)).model_dump(mode="json")
        return self._policy.strip(body, drop=True)

    @staticmethod
    def visible_signals(verdict: LivenessVerdict, key_scopes: Sequence[str]) -> dict[str, float] | None:
        """
        @method LivenessResponsePresenter.visible_signals
        @story US-API03-001
        The full signals go only to a key with the administrator scope (and to the log); any other key gets none.
        """
        if ADMIN_SCOPE not in set(key_scopes):
            return None
        return {str(k): float(v) for k, v in verdict.signals.items() if isinstance(v, int | float) and not isinstance(v, bool)}
