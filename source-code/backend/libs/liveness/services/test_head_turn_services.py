"""
@file     libs/liveness/services/test_head_turn_services.py
@module   Device API: live person
@description
  Tests of the head-turn challenge service and of the head-turn check.
  In plain words: a token works once for its own tenant, the head must turn the asked way by enough degrees, and it must be one person.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-09
"""

import json
import math

import numpy
import pytest

from config.liveness import LivenessSettings
from libs.common import BaseApiException
from libs.liveness import HeadTurnChallengeService, HeadTurnCheckService
from libs.ml_runtime import DecodedImage, DetectedFace, FaceEmbedding, HeadPose


class Store:
    def __init__(self):
        self.data, self.ttl = {}, {}

    def put(self, token, record, ttl_seconds):
        self.data[token], self.ttl[token] = record, ttl_seconds

    def take(self, token):
        return self.data.pop(token, None)


class Tokens:
    """A token source that gives set digits, so both directions can be chosen."""

    def __init__(self, digits="000000"):
        self.digits, self.n = digits, 0

    def new_token(self, nbytes=32):
        self.n += 1
        return f"tok-{self.n:04d}-" + "x" * 16

    def new_digits(self, n):
        return self.digits


def service(store=None, digits="000000", **settings):
    return HeadTurnChallengeService(store or Store(), LivenessSettings(**settings), Tokens(digits))


class TestHeadTurnChallengeService:
    def test_issue_keeps_the_record_without_any_picture_and_names_the_direction(self):
        """@tc TC-API03-018-P06"""
        store = Store()
        issued = service(store, "000000").issue("tenant-a", "verify", "g1", "E-1", None, 0.5)
        record = json.loads(store.data[issued.token])
        assert issued.direction == "turn_left" and "left" in issued.instruction and issued.expires_in_seconds == 35 and issued.required_yaw_change == 9.0
        assert record == {"tenant_id": "tenant-a", "call": "verify", "group_id": "g1", "external_user_id": "E-1", "direction": "turn_left", "top_k": None, "threshold": 0.5}
        assert store.ttl[issued.token] == 35

    def test_the_direction_is_left_or_right_from_the_random_digits(self):
        """@tc TC-API03-018-P07"""
        assert service(digits="000001").issue("t", "identify", "g").direction == "turn_right"
        assert service(digits="000002").issue("t", "identify", "g").direction == "turn_left"

    def test_a_token_works_once_for_its_own_tenant(self):
        """@tc TC-API03-018-P08"""
        svc = service()
        issued = svc.issue("tenant-a", "identify", "g1", None, 5, None)
        first = svc.consume("tenant-a", issued.token)
        assert (first.tenant_id, first.call, first.group_id, first.top_k, first.direction) == ("tenant-a", "identify", "g1", 5, "turn_left")
        assert svc.consume("tenant-a", issued.token) is None

    def test_a_token_of_another_tenant_is_refused_and_removed(self):
        """@tc TC-API03-018-S04"""
        svc = service()
        issued = svc.issue("tenant-a", "verify", "g1", "E-1")
        assert svc.consume("tenant-b", issued.token) is None
        assert svc.consume("tenant-a", issued.token) is None  # a guess cannot be retried

    def test_an_unknown_or_damaged_record_is_refused(self):
        """@tc TC-API03-018-S05"""
        store = Store()
        svc = service(store)
        assert svc.consume("tenant-a", "never-issued-token-1234") is None
        for bad in ("not json", json.dumps({"tenant_id": "tenant-a"}), json.dumps({"tenant_id": "tenant-a", "call": "enrol", "group_id": "g", "external_user_id": None, "direction": "turn_left", "top_k": None, "threshold": None}),
                    json.dumps({"tenant_id": "tenant-a", "call": "verify", "group_id": "g", "external_user_id": None, "direction": "spin", "top_k": None, "threshold": None})):
            store.data["tok-damaged-0000000"] = bad
            assert svc.consume("tenant-a", "tok-damaged-0000000") is None

    def test_a_store_that_fails_is_raised_to_the_caller(self):
        """@tc TC-API03-018-S06"""
        class Down(Store):
            def put(self, *a):
                raise OSError("down")

        with pytest.raises(OSError):
            service(Down()).issue("tenant-a", "verify", "g1", "E-1")

    def test_the_life_follows_the_setting(self):
        """@tc TC-API03-018-P09"""
        store = Store()
        issued = service(store, head_turn_life_seconds=20).issue("t", "verify", "g", "E")
        assert issued.expires_in_seconds == 20 and store.ttl[issued.token] == 20


def picture(tag: int) -> DecodedImage:
    return DecodedImage(64, 64, numpy.full((64, 64, 3), tag, dtype=numpy.uint8))


class Detector:
    def __init__(self, faces_by_tag):
        self.faces = faces_by_tag

    def detect(self, image):
        return self.faces.get(int(image.pixels[0, 0, 0]), [])


class Pose:
    def __init__(self, yaw_by_tag):
        self.yaw = yaw_by_tag

    def estimate(self, image, face):
        return HeadPose(self.yaw[int(image.pixels[0, 0, 0])], 0.0, 0.0)


class Embedder:
    def __init__(self, vector_by_tag):
        self.vectors = vector_by_tag

    def embed(self, image):
        vector = self.vectors[int(image.pixels[0, 0, 0])]
        if vector is None:
            raise BaseApiException()
        return FaceEmbedding(vector, "m")


FACE = [DetectedFace(5, 5, 40, 40, 0.9)]


def checker(yaws, vectors=None, faces=None, **settings):
    tags = list(yaws)
    return HeadTurnCheckService(Detector(faces or {t: FACE for t in tags}), Pose(yaws), Embedder(vectors or {t: (1.0, 0.0) for t in tags}), LivenessSettings(**settings))


class TestHeadTurnCheckService:
    def test_a_turn_to_the_left_is_a_rise_in_yaw_and_passes_at_the_least_turn(self):
        """@tc TC-API03-018-P10"""
        verdict = checker({1: 0.0, 2: 4.0, 3: 9.0}).check([picture(1), picture(2), picture(3)], "turn_left")
        assert verdict.ok and verdict.code is None and verdict.yaw_change == 9.0 and verdict.same_person == pytest.approx(1.0)

    def test_a_turn_to_the_right_is_a_fall_in_yaw(self):
        """@tc TC-API03-018-P11"""
        assert checker({1: 2.0, 2: -12.0}).check([picture(1), picture(2)], "turn_right").ok is True

    def test_a_turn_the_wrong_way_or_too_small_fails(self):
        """@tc TC-API03-018-S07"""
        for yaws, way in (({1: 0.0, 2: 15.0}, "turn_right"), ({1: 0.0, 2: -15.0}, "turn_left"), ({1: 0.0, 2: 8.9}, "turn_left")):
            verdict = checker(yaws).check([picture(1), picture(2)], way)
            assert verdict.ok is False and verdict.code == "HEAD_TURN_CHALLENGE_FAILED"

    def test_the_turn_is_measured_from_the_first_photo_not_from_zero(self):
        """@tc TC-API03-018-P12"""
        assert checker({1: 20.0, 2: 24.0}).check([picture(1), picture(2)], "turn_left").ok is False
        assert checker({1: 20.0, 2: 30.0}).check([picture(1), picture(2)], "turn_left").ok is True

    def test_another_person_in_the_turned_photo_fails(self):
        """@tc TC-API03-018-S08"""
        verdict = checker({1: 0.0, 2: 15.0}, {1: (1.0, 0.0), 2: (0.0, 1.0)}).check([picture(1), picture(2)], "turn_left")
        assert verdict.ok is False and verdict.same_person == 0.0

    def test_the_same_person_floor_is_a_setting(self):
        """@tc TC-API03-018-P13"""
        vectors = {1: (1.0, 0.0), 2: (math.cos(1.2), math.sin(1.2))}  # cosine 0.36
        assert checker({1: 0.0, 2: 15.0}, vectors).check([picture(1), picture(2)], "turn_left").ok is True
        assert checker({1: 0.0, 2: 15.0}, vectors, head_turn_same_person_min=0.5).check([picture(1), picture(2)], "turn_left").ok is False

    def test_a_photo_without_a_face_fails(self):
        """@tc TC-API03-018-S09"""
        assert checker({1: 0.0, 2: 15.0}, faces={1: FACE, 2: []}).check([picture(1), picture(2)], "turn_left").ok is False

    def test_a_template_that_cannot_be_made_fails(self):
        """@tc TC-API03-018-S10"""
        assert checker({1: 0.0, 2: 15.0}, {1: (1.0, 0.0), 2: None}).check([picture(1), picture(2)], "turn_left").ok is False

    def test_one_photo_or_an_unknown_direction_fails(self):
        """@tc TC-API03-018-S11"""
        assert checker({1: 0.0}).check([picture(1)], "turn_left").ok is False
        assert checker({1: 0.0, 2: 15.0}).check([picture(1), picture(2)], "spin").ok is False

    def test_the_largest_face_is_the_one_measured(self):
        """@tc TC-API03-018-P14"""
        seen = []

        class Seeing(Pose):
            def estimate(self, image, face):
                seen.append(face.width)
                return super().estimate(image, face)

        big, small = DetectedFace(0, 0, 50, 50, 0.9), DetectedFace(0, 0, 10, 10, 0.9)
        svc = HeadTurnCheckService(Detector({1: [small, big], 2: [small, big]}), Seeing({1: 0.0, 2: 12.0}), Embedder({1: (1.0, 0.0), 2: (1.0, 0.0)}))
        assert svc.check([picture(1), picture(2)], "turn_left").ok and seen == [50, 50]
