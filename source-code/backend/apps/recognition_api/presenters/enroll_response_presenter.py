"""
@file     apps/recognition_api/presenters/enroll_response_presenter.py
@module   Device API: enrolment
@description
  Shapes the reply of the enrol call from named fields only and removes anything sensitive.
  In plain words: no template, vector, photo or key secret can leave through it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/presenters/enroll_response_presenter.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-05
@contract C-API01-01
@owasp   A02 AC-SEC-API-01-08
"""

from typing import Any

from apps.recognition_api.presenters.base_presenter import BasePresenter
from apps.recognition_api.schemas.enrollment.enroll_response_schema import EnrollResponse


class EnrollResponsePresenter(BasePresenter):
    """
    @class EnrollResponsePresenter
    @story US-API01-001
    @subtask ST-API01-001-BE-05
    @contract C-API01-01
    @owasp A02 AC-SEC-API-01-08
    In plain words: `present(result, request_id)` returns the reply dict. The shape is the `EnrollResponse` model, so only its
    named fields exist; the sensitive-field policy then runs over the whole reply as a second guard.
    @dependencies BasePresenter, EnrollResponse
    Class RTM: US-API01-001 | ST-API01-001-BE-05 | C-API01-01 | A02 AC-SEC-API-01-08
    """

    def present(self, result: Any, request_id: str) -> dict:  # type: ignore[override]
        """
        @method EnrollResponsePresenter.present
        @story US-API01-001
        """
        body = EnrollResponse.from_result(result, request_id).model_dump(mode="json")
        return self._policy.strip(body, drop=True)
