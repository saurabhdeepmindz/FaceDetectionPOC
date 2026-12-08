"""
@file     apps/recognition_api/presenters/inspect_frame_presenter.py
@module   Device API: presence gate
@description
  Builds the inspect-frame reply.
  In plain words: only the ready flag, the code, the hint and the figures; no image, template, key or tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/presenters/inspect_frame_presenter.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-05
@contract C-API04-05
"""

from typing import Any

from apps.recognition_api.presenters.base_presenter import BasePresenter
from apps.recognition_api.schemas.presence_gate.inspect_frame_response_schema import (
    InspectData,
    InspectFigures,
    InspectFrameResponse,
)


class InspectFramePresenter(BasePresenter):
    """
    @class InspectFramePresenter
    @story US-API04-005
    @subtask ST-API04-005-BE-05
    @contract C-API04-05
    @owasp A02 AC-SEC-API-04-07
    In plain words: `present(result, request_id)` returns the reply dict from an `InspectResult`; the sensitive-field policy runs over it as a second guard.
    @dependencies BasePresenter, InspectFrameResponse
    Class RTM: US-API04-005 | ST-API04-005-BE-05 | C-API04-05 | A02 AC-SEC-API-04-07
    """

    def present(self, result: Any, request_id: str) -> dict:  # type: ignore[override]
        """
        @method InspectFramePresenter.present
        @story US-API04-005
        """
        figures = InspectFigures(**result.figures.as_dict() | {"faces_found": int(result.figures.faces_found),
                                                              "background_faces_ignored": int(result.figures.background_faces_ignored)})
        data = InspectData(ready=bool(result.ready), code=result.code, hint=result.hint, figures=figures)
        body = InspectFrameResponse(request_id=request_id, data=data).model_dump(mode="json")
        return self._policy.strip(body, drop=True)
