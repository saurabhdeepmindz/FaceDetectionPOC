"""
@file     tests/api/test_liveness_contract.py
@module   Device API: live person
@description
  Contract test of the standalone call and the challenge call.
  In plain words: both routes are in the OpenAPI document and their replies match the schemas.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/tests/api/test_liveness_contract.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-09
@contract C-API03-01
"""

from apps.recognition_api.main import create_app
from apps.recognition_api.presenters.liveness_response_presenter import LivenessResponsePresenter
from apps.recognition_api.schemas.liveness.challenge_response_schema import ChallengeResponse
from apps.recognition_api.schemas.liveness.liveness_response_schema import LivenessResponse
from libs.liveness import LivenessVerdict


class TestLivenessContract:
    """
    @class TestLivenessContract
    @story US-API03-001
    @subtask ST-API03-001-BE-09
    In plain words: the contract tests of both routes.
    """

    def test_both_routes_are_in_the_openapi_document_as_posts(self):
        """
        @tc TC-API03-001-C01
        @story US-API03-001
        """
        paths = create_app().openapi()["paths"]
        assert set(paths["/v1/faces/liveness"]) == {"post"} and set(paths["/v1/sessions/challenge"]) == {"post"}

    def test_reply_matches_the_schema(self):
        """
        @tc TC-API03-001-C01
        @story US-API03-001
        """
        reply = LivenessResponsePresenter().present(LivenessVerdict(True, "burst", 0.9, "LIVE_MULTI_FRAME_VERIFIED"), "req-1")
        schema = LivenessResponse.model_json_schema()
        assert set(reply) == set(schema["properties"]) == {"request_id", "outcome", "data", "error"}
        assert set(reply["data"]) == set(schema["$defs"]["LivenessData"]["properties"])
        assert LivenessResponse.model_validate(reply).outcome == "live"

    def test_challenge_reply_matches_the_schema(self):
        """
        @tc TC-API03-006-C01
        @story US-API03-006
        """
        schema = ChallengeResponse.model_json_schema()
        assert set(schema["properties"]) == {"request_id", "data", "error"}
        assert set(schema["$defs"]["ChallengeData"]["properties"]) == {"challenge_id", "expires_at", "flash_sequence"}
