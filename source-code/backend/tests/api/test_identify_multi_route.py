"""
@file     tests/api/test_identify_multi_route.py
@module   Device API: recognition
@description
  Tests of POST /v1/faces/identify-multi through the app: off by default, the guard, the checked body and the shape of the reply.
  In plain words: a key that may identify gets one entry per face when the platform owner has switched the call on; otherwise 403; a burst, an infrared picture or a challenge id are refused by name.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-06
@contract C-API02-04
"""
import pytest
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from config.recognition import RecognitionSettings
from libs.common import Principal, UnauthorizedException
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"identify", "recognize"}))
BODY = {"image": "QUJD", "group_id": "site-1"}
RESULT = {"faces_detected": 2, "faces_checked": 2, "faces_not_checked": 0, "matched_count": 1, "faces": [
    {"index": 1, "box": {"left": 0.1, "top": 0.2, "width": 0.3, "height": 0.4}, "outcome": "matched", "external_user_id": "E-1", "similarity": 0.93,
     "ambiguous_match": False, "liveness": {"is_live": True, "tier": "single"}},
    {"index": 2, "box": {"left": 0.5, "top": 0.2, "width": 0.2, "height": 0.3}, "outcome": "refused", "code": "SPOOF_DETECTED_MULTI_FRAME_PAD"}]}


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Multi:
    def __init__(self, error=None):
        self.error, self.sent = error, []

    async def identify_many(self, command):
        self.sent.append(command)
        if self.error:
            raise self.error
        return RESULT


def client(enabled=True, error=None, installed=True):
    app = create_app()
    app.state.identify_guard = Guard()
    app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    app.state.recognition_settings = RecognitionSettings(multi_face_enabled=enabled)
    multi = Multi(error)
    if installed:
        app.state.pipelines = PipelineDependency(multi=multi)
    return TestClient(app, base_url="https://testserver"), multi


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/identify-multi", json=body, headers={"X-API-Key": key})


class TestIdentifyMultiRoute:
    def test_it_is_off_unless_the_platform_owner_switches_it_on(self):
        """@tc TC-API02-019-P06"""
        assert RecognitionSettings().multi_face_enabled is False
        c, multi = client(enabled=False)
        response = post(c)
        assert response.status_code == 403 and response.json()["error"]["code"] == "FEATURE_NOT_ENABLED" and multi.sent == []

    def test_one_entry_per_face_with_the_names_only_for_matches(self):
        """@tc TC-API02-019-P07"""
        c, multi = client()
        response = post(c)
        body = response.json()
        assert response.status_code == 200 and body["outcome"] == "matched" and body["data"]["matched_count"] == 1
        assert body["data"]["faces"][0]["external_user_id"] == "E-1" and "external_user_id" not in body["data"]["faces"][1]
        assert body["data"]["faces"][1]["code"] == "SPOOF_DETECTED_MULTI_FRAME_PAD" and "candidates" not in str(body)
        assert (multi.sent[0].tenant_id, multi.sent[0].group_id) == ("tenant-a", "site-1") and response.headers["Cache-Control"] == "no-store"

    def test_no_match_at_all_is_still_200(self):
        """@tc TC-API02-019-P08"""
        c, multi = client()
        original = RESULT["faces"][0]
        miss = {**RESULT, "matched_count": 0, "faces": [{k: v for k, v in original.items() if k != "external_user_id"} | {"outcome": "not_matched"}]}
        multi.identify_many = lambda command: _async(miss)
        assert post(c).json()["outcome"] == "not_matched"

    def test_no_key_is_401_and_a_photo_with_no_face_is_422(self):
        """@tc TC-API02-019-P09"""
        c, _ = client()
        assert post(c, key="bad").status_code == 401
        c, _ = client(error=PhotoRejectedException("NO_FACE", "No face.", "Look at the camera."))
        assert post(c).status_code == 422 and post(c).json()["error"]["code"] == "NO_FACE"

    @pytest.mark.parametrize("body", [
        {"group_id": "site-1"},                                                   # no image
        {"image": "QUJD"},                                                         # no group
        {"frames": ["QUJD", "REVG"], "group_id": "site-1"},                        # a burst is not a group photo
        {"image": "QUJD", "group_id": "site-1", "ir_image": "QUJD"},
        {"image": "QUJD", "group_id": "site-1", "challenge_id": "c" * 20},
        {"image": "QUJD", "group_id": "site-1", "top_k": 3},                        # unknown field
        {"image": "QUJD", "group_id": "bad id!"},
        {"image": "QUJD", "group_id": "site-1", "threshold": 2},
    ])
    def test_a_bad_body_is_refused_with_field_names_only(self, body):
        """@tc TC-API02-019-S02"""
        c, multi = client()
        response = post(c, body)
        assert response.status_code == 400 and multi.sent == []

    def test_without_the_pipeline_it_is_503(self):
        """@tc TC-API02-019-S03"""
        c, _ = client(installed=False)
        assert post(c).status_code == 503


async def _async(value):
    return value
