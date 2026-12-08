"""
@file     apps/recognition_api/presenters/test_liveness_response_presenter.py
@module   Device API: live person
@description
  Tests of the liveness reply and its presenter.
  In plain words: a device key gets verdict, tier, score band and reason only; the signals go to an administrator-scope key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/presenters/test_liveness_response_presenter.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-05
"""

from apps.recognition_api.presenters.liveness_response_presenter import LivenessResponsePresenter
from apps.recognition_api.schemas.liveness.liveness_response_schema import LivenessResponse
from libs.liveness import LivenessVerdict

SIGNALS = {"face_change": 0.6, "rigidity": 0.2, "glare": 0.01, "note": "text is dropped"}
LIVE = LivenessVerdict(True, "burst", 0.91, "LIVE_MULTI_FRAME_VERIFIED", signals=SIGNALS)
SPOOF = LivenessVerdict(False, "single", 0.2, "SPOOF_DETECTED_PASSIVE_PAD", weaker_tier=True)


class TestLivenessResponse:
    """
    @class TestLivenessResponse
    @story US-API03-001
    @subtask ST-API03-001-BE-05
    In plain words: the tests of the liveness reply.
    """

    def test_reply_has_named_fields_and_a_band_not_a_number(self):
        """
        @tc TC-API03-001-J01
        @story US-API03-001
        """
        reply = LivenessResponsePresenter().present(LIVE, "req-1", ["liveness"])
        schema = LivenessResponse.model_json_schema()
        assert set(reply) == set(schema["properties"]) and reply["outcome"] == "live"
        assert reply["data"]["score_band"] == "high" and "0.91" not in str(reply) and reply["data"]["signals"] is None
        assert LivenessResponse.model_validate(reply).data.tier == "burst"

    def test_spoof_reply_and_weaker_tier_mark(self):
        """
        @tc TC-API03-001-P01
        @story US-API03-001
        """
        reply = LivenessResponsePresenter().present(SPOOF, "r")
        assert reply["outcome"] == "not_live" and reply["data"]["reason_code"] == "SPOOF_DETECTED_PASSIVE_PAD"
        assert reply["data"]["weaker_check"] is True and reply["data"]["score_band"] == "low"

    def test_signals_only_for_administrator_scope(self):
        """
        @tc TC-API03-001-S01
        @story US-API03-001
        @owasp A02 AC-SEC-API-03-16
        """
        device = LivenessResponsePresenter().present(LIVE, "r", ["liveness"])
        admin = LivenessResponsePresenter().present(LIVE, "r", ["liveness", "admin"])
        assert device["data"]["signals"] is None and admin["data"]["signals"] == {"face_change": 0.6, "rigidity": 0.2, "glare": 0.01}

    def test_no_employee_or_photo_field_exists(self):
        """
        @tc TC-API03-001-S02
        @story US-API03-001
        """
        names = set(LivenessResponse.model_json_schema()["$defs"]["LivenessData"]["properties"])
        assert not {"employee", "external_user_id", "similarity", "candidates", "image", "photo"} & names

    def test_bands(self):
        """
        @tc -
        @story US-API03-001
        """
        pick = lambda score: LivenessResponsePresenter().present(LivenessVerdict(True, "burst", score, "X"), "r")["data"]["score_band"]
        assert (pick(0.57), pick(0.58), pick(0.77), pick(0.78)) == ("low", "borderline", "borderline", "high")
