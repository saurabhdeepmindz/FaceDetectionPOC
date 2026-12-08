"""
@file     tests/api/test_verify_identify_contract.py
@module   Device API: recognition
@description
  Contract tests of the verify and identify replies.
  In plain words: the replies hold exactly the named fields; nothing sensitive leaves; a device key does not see look-alike names.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/api/test_verify_identify_contract.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-10
"""

import pytest

from apps.recognition_api.presenters.identify_response_presenter import IdentifyResponsePresenter
from apps.recognition_api.presenters.verify_response_presenter import VerifyResponsePresenter
from apps.recognition_api.schemas.recognition.verify_response_schema import VerifyResponse

GATE = {"face_height_pct": 41.0, "face_center_offset_pct": 3.0, "yaw": 2.0, "pitch": 1.0, "roll": 0.5, "faces_found": 1, "background_faces_ignored": 0}
LIVE = {"is_live": True, "tier": "burst", "score": 0.97, "reason": None}
VERIFY = {"matched": True, "external_user_id": "E-100", "group_id": "site-1", "similarity": 0.91, "threshold_used": 0.6, "liveness": LIVE,
          "gate": GATE, "timings_ms": {"total": 120.5}, "embedding": [0.1], "template": "SECRET", "photo": "QUJD", "api_secret": "x"}
CANDIDATES = [
    {"tenant_id": "t1", "group_id": "g1", "external_user_id": "E-1", "similarity": 1.7, "vector": [0.1]},
    {"tenant_id": "t1", "group_id": "g1", "external_user_id": "E-2", "similarity": 0.55},
    {"tenant_id": "t2", "group_id": "g1", "external_user_id": "OTHER-TENANT", "similarity": 0.99},
    {"tenant_id": "t1", "group_id": "g9", "external_user_id": "OTHER-GROUP", "similarity": 0.98},
]
IDENTIFY = {"matched": True, "candidates": CANDIDATES, "background_faces_ignored": 1, "liveness": LIVE, "timings_ms": {"total": 150}}


class TestRecognitionContract:
    """
    @class TestRecognitionContract
    @story US-API02-001
    @subtask ST-API02-001-BE-10
    In plain words: the tests of the verify and identify replies.
    """

    def test_reply_matches_openapi(self):
        """
        @tc TC-API02-001-J01
        @story US-API02-001
        """
        reply = VerifyResponsePresenter().present(VERIFY, "req-1")
        schema = VerifyResponse.model_json_schema()
        assert set(reply) == set(schema["properties"]) == {"request_id", "outcome", "data", "error"}
        assert set(reply["data"]) == set(schema["$defs"]["VerifyData"]["properties"])
        assert reply["outcome"] == "matched" and reply["error"] is None
        assert VerifyResponse.model_validate(reply).data.matched is True

    def test_non_match_is_an_ordinary_reply(self):
        """
        @tc TC-API02-001-P01
        @story US-API02-001
        """
        reply = VerifyResponsePresenter().present({**VERIFY, "matched": False, "similarity": 0.2}, "r")
        assert reply["outcome"] == "not_matched" and reply["data"]["matched"] is False

    def test_nothing_sensitive_leaves_verify(self):
        """
        @tc TC-API02-001-J04
        @story US-API02-001
        @owasp A02 AC-SEC-API-02-08
        """
        text = str(VerifyResponsePresenter().present(VERIFY, "r"))
        for secret in ("SECRET", "embedding", "api_secret", "QUJD"):
            assert secret not in text

    def test_similarity_is_clamped(self):
        """
        @tc TC-API02-001-P04
        @story US-API02-001
        """
        clamp = VerifyResponsePresenter._clamp
        assert (clamp(1.7), clamp(-0.2), clamp(float("nan")), clamp("x"), clamp(None), clamp(True)) == (1.0, 0.0, 0.0, 0.0, 0.0, 0.0)
        assert VerifyResponsePresenter().present({**VERIFY, "similarity": 5}, "r")["data"]["similarity"] == 1.0

    def test_checks_not_run_are_named_in_the_reply(self):
        """
        @tc TC-API02-002-S01
        @story US-API02-002
        @owasp A09 AC-SEC-API-02-17
        """
        reply = VerifyResponsePresenter().present({**VERIFY, "checks_not_run": ["presence"]}, "r")
        assert reply["data"]["checks_not_run"] == ["presence"]
        assert VerifyResponsePresenter().present(VERIFY, "r")["data"]["checks_not_run"] == []

    def test_identify_device_key_sees_decision_and_match_only(self):
        """
        @tc TC-API02-003-S01
        @story US-API02-003
        @owasp A01 AC-SEC-API-02-18
        """
        reply = IdentifyResponsePresenter().present(IDENTIFY, "r", "t1", "g1", ["identify"])
        data = reply["data"]
        assert data["candidates"] == [] and data["best_match"] == {"external_user_id": "E-1", "similarity": 1.0}
        assert "E-2" not in str(reply)

    def test_identify_non_match_names_nobody_to_a_device_key(self):
        """
        @tc TC-API02-003-S02
        @story US-API02-003
        @owasp A02 AC-SEC-API-02-18
        """
        reply = IdentifyResponsePresenter().present({**IDENTIFY, "matched": False}, "r", "t1", "g1", ["identify"])
        assert reply["outcome"] == "not_matched" and reply["data"]["best_match"] is None and "E-1" not in str(reply)

    def test_identify_admin_scope_sees_ranked_candidates_of_its_own_tenant_and_group(self):
        """
        @tc TC-API02-003-J01
        @story US-API02-003
        @owasp A01 AC-SEC-API-02-15
        """
        reply = IdentifyResponsePresenter().present(IDENTIFY, "r", "t1", "g1", ["identify", "admin"])
        names = [c["external_user_id"] for c in reply["data"]["candidates"]]
        assert names == ["E-1", "E-2"] and "OTHER" not in str(reply) and "vector" not in str(reply)
        assert all(0.0 <= c["similarity"] <= 1.0 for c in reply["data"]["candidates"])

    def test_identify_with_no_candidates(self):
        """
        @tc TC-API02-003-P01
        @story US-API02-003
        """
        reply = IdentifyResponsePresenter().present({**IDENTIFY, "matched": False, "candidates": []}, "r", "t1", "g1", ["admin"])
        assert reply["data"]["best_similarity"] == 0.0 and reply["data"]["candidates"] == []
        with pytest.raises(KeyError):
            IdentifyResponsePresenter().present({}, "r", "t1", "g1", [])
