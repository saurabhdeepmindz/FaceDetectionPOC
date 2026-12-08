"""
@file     apps/recognition_api/schemas/presence_gate/test_inspect_frame_schemas.py
@module   Device API: presence gate
@description
  Tests of the inspect-frame request, reply and presenter.
  In plain words: mode and image checked, no tenant accepted, only named fields in the reply.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/schemas/presence_gate/test_inspect_frame_schemas.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-07
@contract C-API04-05
"""

import pytest

from apps.recognition_api.presenters.inspect_frame_presenter import InspectFramePresenter
from apps.recognition_api.schemas.presence_gate.inspect_frame_request_schema import InspectFrameRequest
from apps.recognition_api.schemas.presence_gate.inspect_frame_response_schema import InspectFrameResponse
from libs.common import InvalidRequestException
from libs.ml_runtime import InvalidImageException
from libs.presence_gate import GateFigures, InspectResult

PIC = "QUJD"


class TestInspectFrameSchemas:
    """
    @class TestInspectFrameSchemas
    @story US-API04-005
    @subtask ST-API04-005-BE-07
    In plain words: the tests of the inspect-frame request, reply and presenter.
    """

    def test_a_good_request(self):
        """
        @tc TC-API04-005-J01
        @story US-API04-005
        """
        req = InspectFrameRequest.from_body({"image": PIC, "mode": "enroll"})
        assert req.mode == "enroll" and req.image_bytes() == b"ABC"

    @pytest.mark.parametrize("body", [{"image": PIC, "mode": "other"}, {"image": PIC}, {"mode": "verify"}, {"image": PIC, "mode": "verify", "tenant_id": "x"},
                                      {"image": PIC, "mode": "verify", "group_id": "g"}, {"image": 5, "mode": "verify"}, []])
    def test_bad_requests_are_400(self, body):
        """
        @tc TC-API04-005-P01
        @story US-API04-005
        @owasp A03 AC-SEC-API-04-05
        """
        with pytest.raises(InvalidRequestException):
            InspectFrameRequest.from_body(body)

    def test_a_web_address_or_data_url_is_invalid_image(self):
        """
        @tc TC-API04-005-S02
        @story US-API04-005
        @owasp A03 AC-SEC-API-04-05
        """
        for bad in ("http://10.0.0.1/x.jpg", "data:image/png;base64,QUJD", "not base64!", ""):
            with pytest.raises(InvalidImageException):
                InspectFrameRequest.from_body({"image": bad, "mode": "verify"})

    def test_the_reply_has_only_named_fields_and_matches_the_schema(self):
        """
        @tc TC-API04-005-J03
        @story US-API04-005
        @owasp A02 AC-SEC-API-04-07
        """
        result = InspectResult(False, "ROAMING_TOO_FAR", "Step closer.", GateFigures(face_height_pct=9.5, faces_found=1))
        body = InspectFramePresenter().present(result, "req-1")
        schema = InspectFrameResponse.model_json_schema()
        assert set(body) == set(schema["properties"]) == {"request_id", "outcome", "data", "error"}
        assert set(body["data"]) == {"ready", "code", "hint", "figures"} and body["data"]["figures"]["face_height_pct"] == 9.5
        assert InspectFrameResponse.model_validate(body).data.ready is False
        ready = InspectFramePresenter().present(InspectResult(True, None, "Hold still.", GateFigures()), "req-2")
        assert ready["data"]["ready"] is True and ready["data"]["code"] is None and ready["error"] is None
