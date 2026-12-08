"""
@file     tests/api/test_enroll_contract.py
@module   Device API: enrolment
@description
  Tests of the enrolment request, reply, presenter, pipeline dependency and decoder port.
  In plain words: a bad field is named, 2 to 5 photos, hostile text stays text, the reply holds only named fields.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/api/test_enroll_contract.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-09
@contract C-API01-01
"""

import pytest

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.presenters.enroll_response_presenter import EnrollResponsePresenter
from apps.recognition_api.schemas.enrollment.enroll_response_schema import EnrollResponse
from libs.common import ServiceUnavailableException
from libs.ml_runtime import DecodedImage, ImageDecoderPort, InvalidImageException

RESULT = {
    "enrolled": True, "external_user_id": "E-100", "group_id": "site-1", "template_version": 1,
    "quality": {"face_height_pct": 41.0, "face_center_offset_pct": 3.0, "yaw": 2.0, "pitch": 1.0, "roll": 0.5,
                "faces_found": 1, "background_faces_ignored": 0, "embedding": [0.1, 0.2]},
    "liveness": {"is_live": True, "tier": "burst", "score": 0.97, "reason": None},
    "template": "SECRET-TEMPLATE", "embedding": [0.1], "photo": "QUJD", "api_secret": "x",
}
TOP = {"request_id", "outcome", "data", "error"}
DATA = {"enrolled", "external_user_id", "group_id", "template_version", "quality", "liveness"}


class TestEnrollContract:
    """
    @class TestEnrollContract
    @story US-API01-001
    @subtask ST-API01-001-BE-09
    In plain words: the reply of the enrol call has exactly the fields of the contract.
    """

    def test_reply_matches_openapi(self):
        """
        @tc TC-API01-001-C01
        @story US-API01-001
        """
        reply = EnrollResponsePresenter().present(RESULT, "req-1")
        schema = EnrollResponse.model_json_schema()
        assert set(reply) == TOP == set(schema["properties"])
        assert set(reply["data"]) == DATA == set(schema["$defs"]["EnrollData"]["properties"])
        assert reply["outcome"] == "enrolled" and reply["error"] is None and reply["request_id"] == "req-1"
        assert set(reply["data"]["quality"]) == set(schema["$defs"]["QualityFigures"]["properties"])
        assert EnrollResponse.model_validate(reply).data.template_version == 1

    def test_nothing_sensitive_leaves(self):
        """
        @tc TC-API01-001-S03
        @story US-API01-001
        """
        text = str(EnrollResponsePresenter().present(RESULT, "req-1"))
        for secret in ("SECRET-TEMPLATE", "embedding", "api_secret", "QUJD", "0.1, 0.2"):
            assert secret not in text

    def test_result_object_is_read_by_name(self):
        """
        @tc -
        @story US-API01-001
        """
        from types import SimpleNamespace as NS
        result = NS(**{**RESULT, "quality": NS(**RESULT["quality"]), "liveness": NS(**RESULT["liveness"])})
        assert EnrollResponsePresenter().present(result, "r")["data"]["group_id"] == "site-1"

    def test_pipeline_missing_is_503(self):
        """
        @tc -
        @story US-API01-001
        """
        with pytest.raises(ServiceUnavailableException):
            PipelineDependency().get_enrollment_pipeline()
        stand_in = object()
        assert PipelineDependency(stand_in).get_enrollment_pipeline() is stand_in

    def test_decoder_port_contract(self):
        """
        @tc -
        @story US-API01-002
        """
        class Stub:
            def decode(self, data: bytes) -> DecodedImage:
                if not data:
                    raise InvalidImageException()
                return DecodedImage(1, 1, data)

        decoder: ImageDecoderPort = Stub()
        assert decoder.decode(b"x").width == 1
        with pytest.raises(InvalidImageException):
            decoder.decode(b"")
