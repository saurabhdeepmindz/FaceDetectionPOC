"""
@file     apps/recognition_api/presenters/identify_response_presenter.py
@module   Device API: recognition
@description
  Shapes the reply of the identify call: the decision, the best match, and the ranked candidates only for an administrator-scope key; keeps to the caller's tenant and group.
  In plain words: a device key learns the decision and the match, not the names of look-alike staff; no vector leaves.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/presenters/identify_response_presenter.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-03
@contract C-API02-02
@owasp   A01 AC-SEC-API-02-15, AC-SEC-API-02-18
@owasp   A02 AC-SEC-API-02-15, AC-SEC-API-02-18
"""

from collections.abc import Mapping, Sequence
from typing import Any

from apps.recognition_api.presenters.base_presenter import BasePresenter
from apps.recognition_api.presenters.check_result_presenter import CheckResultPresenter
from apps.recognition_api.presenters.verify_response_presenter import VerifyResponsePresenter
from apps.recognition_api.schemas.recognition.identify_response_schema import IdentifyResponse

ADMIN_SCOPE = "admin"
CANDIDATE_FIELDS = ("external_user_id", "similarity")


class IdentifyResponsePresenter(BasePresenter):
    """
    @class IdentifyResponsePresenter
    @story US-API02-003
    @subtask ST-API02-003-BE-03
    @contract C-API02-02
    @owasp A01 AC-SEC-API-02-15, AC-SEC-API-02-18
    @owasp A02 AC-SEC-API-02-15, AC-SEC-API-02-18
    In plain words: `present(result, request_id, tenant_id, group_id, key_scopes)` returns the reply dict.
    @dependencies BasePresenter, VerifyResponsePresenter._clamp
    Class RTM: US-API02-003 | ST-API02-003-BE-03 | C-API02-02 | A01, A02 AC-SEC-API-02-15, AC-SEC-API-02-18
    """

    def present(self, result: Any, request_id: str, tenant_id: str, group_id: str, key_scopes: Sequence[str]) -> dict:  # type: ignore[override]
        """
        @method IdentifyResponsePresenter.present
        @story US-API02-003
        Candidates of another tenant or group are dropped; similarity is clamped; the best match is named only when the decision is matched.
        """
        matched = bool(result["matched"])
        mine = self._own(result.get("candidates", []), tenant_id, group_id)
        best = mine[0] if mine else None
        data = {
            "matched": matched,
            "best_match": self._candidate(best) if (matched and best) else None,
            "best_similarity": VerifyResponsePresenter._clamp(best["similarity"]) if best else 0.0,
            "ambiguous_match": bool(result.get("ambiguous_match", False)) and matched,
            "candidates": self.visible_candidates(mine, key_scopes),
            "background_faces_ignored": int(result.get("background_faces_ignored", 0)),
            "liveness": dict(result.get("liveness", {})),
            "timings_ms": {str(k): float(v) for k, v in dict(result.get("timings_ms", {})).items()},
            "checks_not_run": [str(c) for c in result.get("checks_not_run", [])],
        }
        body = IdentifyResponse.from_result(data, request_id).model_dump(mode="json")
        body["data"]["result"] = CheckResultPresenter().present(matched, "identify")
        return self._policy.strip(body, drop=True)

    def visible_candidates(self, candidates: Sequence[Mapping], key_scopes: Sequence[str]) -> list[dict]:
        """
        @method IdentifyResponsePresenter.visible_candidates
        @story US-API02-003
        The ranked list goes only to a key with the administrator scope; any other key gets an empty list (AC-SEC-API-02-18).
        """
        if ADMIN_SCOPE not in set(key_scopes):
            return []
        return [self._candidate(c) for c in candidates]

    @staticmethod
    def _own(candidates: Sequence[Mapping], tenant_id: str, group_id: str) -> list[Mapping]:
        return [c for c in candidates if c.get("tenant_id") == tenant_id and c.get("group_id") == group_id]

    @staticmethod
    def _candidate(candidate: Mapping) -> dict:
        return {"external_user_id": candidate["external_user_id"], "similarity": VerifyResponsePresenter._clamp(candidate["similarity"])}
