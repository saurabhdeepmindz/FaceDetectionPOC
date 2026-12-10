"""
@file     apps/recognition_api/presenters/verify_response_presenter.py
@module   Device API: recognition
@description
  Shapes the reply of the verify call from named fields only, clamps the similarity and removes anything sensitive.
  In plain words: no template, vector, photo or key secret can leave through it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/presenters/verify_response_presenter.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-06
@contract C-API02-01
@owasp   A02 AC-SEC-API-02-08
"""

import math
from collections.abc import Mapping
from typing import Any

from apps.recognition_api.presenters.base_presenter import BasePresenter
from apps.recognition_api.presenters.check_result_presenter import CheckResultPresenter
from apps.recognition_api.schemas.recognition.verify_response_schema import VerifyResponse


class VerifyResponsePresenter(BasePresenter):
    """
    @class VerifyResponsePresenter
    @story US-API02-001
    @subtask ST-API02-001-BE-06
    @contract C-API02-01
    @owasp A02 AC-SEC-API-02-08
    In plain words: `present(result, request_id)` returns the reply dict; the model has only named fields and the
    sensitive-field policy runs over it as a second guard.
    @dependencies BasePresenter, VerifyResponse
    Class RTM: US-API02-001 | ST-API02-001-BE-06 | C-API02-01 | A02 AC-SEC-API-02-08
    """

    def present(self, result: Any, request_id: str) -> dict:  # type: ignore[override]
        """
        @method VerifyResponsePresenter.present
        @story US-API02-001
        """
        fixed = dict(result) if isinstance(result, Mapping) else {n: getattr(result, n) for n in dir(result) if not n.startswith("_")}
        fixed["similarity"] = self._clamp(fixed.get("similarity"))
        body = VerifyResponse.from_result(fixed, request_id).model_dump(mode="json")
        body["data"]["result"] = CheckResultPresenter().present(bool(body["data"]["matched"]), "verify")
        return self._policy.strip(body, drop=True)

    @staticmethod
    def _clamp(value: Any) -> float:
        """
        @method VerifyResponsePresenter._clamp
        @story US-API02-001
        A similarity outside 0.0 to 1.0 (or not a number) is pulled into range; a bad value becomes 0.0.
        """
        if isinstance(value, bool) or not isinstance(value, int | float) or math.isnan(value):
            return 0.0
        return min(1.0, max(0.0, float(value)))
