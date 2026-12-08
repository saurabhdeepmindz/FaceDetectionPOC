"""
@file     libs/recognition/services/decision_service.py
@module   Device API: recognition
@description
  Decides matched or not matched: the threshold used can only be made stricter than the site value and never below the platform minimum.
  In plain words: a caller can raise the bar but never lower it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/decision_service.py
@lld-synced v0.1
@status   built
@story    US-API02-006
@subtask  ST-API02-006-BE-02
@contract C-API02-01
@owasp   A01 AC-SEC-API-02-14
"""

from dataclasses import dataclass

from config.recognition import RecognitionSettings

DEFAULT_SITE_THRESHOLD = RecognitionSettings().default_threshold


@dataclass(frozen=True)
class Decision:
    """The decision, the threshold used, and whether the caller's threshold was used or changed."""

    matched: bool
    threshold_used: float
    request_threshold_used: bool
    request_threshold_changed: bool


class DecisionService:
    """
    @class DecisionService
    @story US-API02-006
    @subtask ST-API02-006-BE-02
    @contract C-API02-01
    @owasp A01 AC-SEC-API-02-14
    In plain words: `decide(similarity, site_threshold, min_threshold, request_threshold)` returns a `Decision`. Threshold used = the
    highest of the site value, the platform minimum and the request value. A request below the site value or the minimum is raised
    (open point 2 of the LLD allows refusing instead; raising is used).
    @dependencies none
    Class RTM: US-API02-006 | ST-API02-006-BE-02 | C-API02-01 | A01 AC-SEC-API-02-14
    """

    def decide(self, similarity: float, site_threshold: float | None, min_threshold: float, request_threshold: float | None = None) -> Decision:
        """
        @method DecisionService.decide
        @story US-API02-006
        Matched when the similarity reaches the threshold used; the reply names that threshold.
        """
        used, changed = self.effective_threshold(site_threshold, min_threshold, request_threshold)
        return Decision(matched=float(similarity) >= used, threshold_used=used, request_threshold_used=request_threshold is not None,
                        request_threshold_changed=changed)

    def effective_threshold(self, site_threshold: float | None, min_threshold: float, request_threshold: float | None) -> tuple[float, bool]:
        """
        @method DecisionService.effective_threshold
        @story US-API02-006
        Steps 1 to 3: start from the site value (default 0.42) and the platform minimum; a request value above them is allowed; one
        below is raised and reported as changed.
        """
        floor = max(DEFAULT_SITE_THRESHOLD if site_threshold is None else float(site_threshold), float(min_threshold))
        if request_threshold is None:
            return floor, False
        asked = float(request_threshold)
        return (asked, False) if asked >= floor else (floor, True)
