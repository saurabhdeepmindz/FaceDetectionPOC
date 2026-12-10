"""
@file     libs/pipeline/services/test_multi_face_identify_service.py
@module   Device API: recognition
@description
  Tests of the group-photo identify service and the face cropper, with fake parts.
  In plain words: every usable face of one photo is cut out and checked on its own; a refused face is an entry, not an error; the number of faces is limited; a photo with no face is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-05
"""
import asyncio
import base64

import numpy
import pytest

from libs.common import ServiceUnavailableException
from libs.ml_runtime import DecodedImage, DetectedFace, FaceCropperService, InvalidImageException
from libs.pipeline import MultiCommand, MultiFaceIdentifyService
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException

PHOTO = base64.b64encode(b"photo").decode()
COMMAND = MultiCommand("tenant-a", "key-1", "g1", (PHOTO,), 0.5)
IMAGE = DecodedImage(400, 300, numpy.zeros((300, 400, 3), dtype=numpy.uint8))


def face(x, y, size):
    return DetectedFace(x, y, size, size, 0.99)


class Decoder:
    def decode(self, data):
        if data == b"bad":
            raise InvalidImageException()
        return IMAGE


class Detector:
    def __init__(self, faces, fail=False):
        self.faces, self.fail = faces, fail

    def detect(self, image):
        if self.fail:
            raise RuntimeError("model broke")
        return self.faces


class Pipeline:
    """Answers per face from the jpeg bytes it receives: crops are told apart by their size."""

    def __init__(self, script=None):
        self.script, self.commands = script or {}, []

    async def identify(self, command):
        self.commands.append(command)
        outcome = self.script.get(len(self.commands), "match")
        if isinstance(outcome, Exception):
            raise outcome
        if outcome == "match":
            return {"matched": True, "ambiguous_match": False, "candidates": [{"external_user_id": f"E-{len(self.commands)}", "similarity": 0.91}], "liveness": {"is_live": True, "tier": "single"}}
        return {"matched": False, "candidates": [{"external_user_id": "E-9", "similarity": 0.2}], "liveness": {"is_live": True, "tier": "single"}}


def service(faces, pipeline=None, max_faces=8, fail=False):
    return MultiFaceIdentifyService(Decoder(), Detector(faces, fail), FaceCropperService(), pipeline or Pipeline(), max_faces)


def run(svc, command=COMMAND):
    return asyncio.run(svc.identify_many(command))


class TestMultiFaceIdentify:
    def test_every_face_is_checked_on_its_own_biggest_first(self):
        """@tc TC-API02-019-J01"""
        pipe = Pipeline()
        out = run(service([face(10, 10, 60), face(200, 50, 120), face(300, 150, 80)], pipe))
        assert out["faces_detected"] == out["faces_checked"] == 3 and out["faces_not_checked"] == 0 and out["matched_count"] == 3
        assert [e["external_user_id"] for e in out["faces"]] == ["E-1", "E-2", "E-3"] and out["faces"][0]["box"]["width"] > out["faces"][1]["box"]["width"]
        assert len(pipe.commands) == 3 and all(len(c.photos) == 1 and c.allow_challenge is False and c.top_k == 1 for c in pipe.commands)

    def test_each_face_command_carries_the_tenant_key_group_and_threshold_and_a_real_jpeg(self):
        """@tc TC-API02-019-J02"""
        pipe = Pipeline()
        run(service([face(10, 10, 80)], pipe))
        command = pipe.commands[0]
        assert (command.tenant_id, command.key_id, command.group_id, command.threshold) == ("tenant-a", "key-1", "g1", 0.5)
        assert base64.b64decode(command.photos[0])[:3] == b"\xff\xd8\xff"

    def test_a_refused_face_is_an_entry_and_the_others_still_run(self):
        """@tc TC-API02-019-J03"""
        pipe = Pipeline({2: PhotoRejectedException("SPOOF_DETECTED_MULTI_FRAME_PAD", "m", "h")})
        out = run(service([face(10, 10, 120), face(200, 10, 100), face(300, 10, 80)], pipe))
        assert [e["outcome"] for e in out["faces"]] == ["matched", "refused", "matched"] and out["faces"][1]["code"] == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert out["matched_count"] == 2 and "external_user_id" not in out["faces"][1]

    def test_a_non_match_has_its_best_similarity_and_no_name(self):
        """@tc TC-API02-019-J04"""
        out = run(service([face(10, 10, 80)], Pipeline({1: "miss"})))
        entry = out["faces"][0]
        assert entry["outcome"] == "not_matched" and entry["similarity"] == 0.2 and "external_user_id" not in entry

    def test_the_number_of_faces_is_limited_and_the_rest_counted(self):
        """@tc TC-API02-019-J05"""
        pipe = Pipeline()
        out = run(service([face(i * 30, 10, 60 + i) for i in range(5)], pipe, max_faces=3))
        assert out["faces_detected"] == 5 and out["faces_checked"] == 3 and out["faces_not_checked"] == 2 and len(pipe.commands) == 3

    def test_tiny_boxes_are_not_faces_to_check(self):
        """@tc TC-API02-019-J06"""
        out = run(service([face(10, 10, 10), face(100, 100, 80)]))
        assert out["faces_detected"] == 1

    def test_no_usable_face_is_refused_no_face(self):
        """@tc TC-API02-019-P01"""
        for faces in ([], [face(5, 5, 8)]):
            with pytest.raises(PhotoRejectedException) as caught:
                run(service(faces))
            assert caught.value.code == "NO_FACE"

    def test_a_bad_picture_is_an_invalid_image_and_a_failing_model_is_503(self):
        """@tc TC-API02-019-P02"""
        with pytest.raises(InvalidImageException):
            run(service([face(10, 10, 80)]), MultiCommand("t", "k", "g", (base64.b64encode(b"bad").decode(),)))
        with pytest.raises(ServiceUnavailableException):
            run(service([face(10, 10, 80)], fail=True))

    def test_a_failing_store_or_service_in_one_face_fails_the_whole_call(self):
        """@tc TC-API02-019-S01"""
        with pytest.raises(ServiceUnavailableException):
            run(service([face(10, 10, 80), face(150, 10, 70)], Pipeline({2: ServiceUnavailableException()})))


class TestCropper:
    def test_boxes_are_shares_of_the_picture_and_stay_inside_it(self):
        """@tc TC-API02-019-P03"""
        crops = FaceCropperService().crops(IMAGE, [face(380, 280, 100), face(-20, -20, 80)], margin=0.3)
        assert len(crops) == 2
        for crop in crops:
            assert 0.0 <= crop.left <= 1.0 and 0.0 <= crop.top <= 1.0 and 0.0 < crop.width <= 1.0 and 0.0 < crop.height <= 1.0

    def test_a_face_that_lies_outside_the_picture_gives_no_crop(self):
        """@tc TC-API02-019-P04"""
        assert FaceCropperService().crops(IMAGE, [face(900, 900, 80)]) == []

    def test_the_crop_is_a_decodable_jpeg_of_the_widened_box(self):
        """@tc TC-API02-019-P05"""
        import cv2

        crop = FaceCropperService().crops(IMAGE, [face(100, 100, 100)], margin=0.5)[0]
        decoded = cv2.imdecode(numpy.frombuffer(crop.jpeg, numpy.uint8), 1)
        assert decoded.shape[:2] == (200, 200)
