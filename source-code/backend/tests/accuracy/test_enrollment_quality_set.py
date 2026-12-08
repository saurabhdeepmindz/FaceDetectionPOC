"""
@file     tests/accuracy/test_enrollment_quality_set.py
@module   Device API: enrolment
@description
  The enrolment quality gate on the labelled set (made-up measurements).
  In plain words: every labelled case gets its code, nothing is stored on a refusal, and the good ones are enrolled.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/accuracy/test_enrollment_quality_set.py
@lld-synced v0.1
@status   built
@story    US-API01-015
@subtask  ST-API01-015-IN-01
"""
import base64
import json
from pathlib import Path

import pytest

from libs.ml_runtime import DecodedImage, InvalidImageException
from libs.pipeline import FaceFigure, ImageFigures, ProfileGateService
from tests.security.helpers.enroll_app_kit import build

CASES = json.loads((Path(__file__).resolve().parents[1] / "data" / "datasets.json").read_text(encoding="utf-8"))["enrollment_quality"]["cases"]


def _figures(raw: dict) -> ImageFigures:
    return ImageFigures(tuple(FaceFigure(**f) for f in raw["faces"]), raw["sharpness"], raw["brightness"])


class SetFigures:
    """Reads the labelled figures by the picture text `<case>/<number>`."""

    def __init__(self) -> None:
        self.by_name = {f"{c['id']}/{i}": p for c in CASES for i, p in enumerate(c["photos"])}

    def measure(self, image: DecodedImage) -> ImageFigures:
        return _figures(self.by_name[image.pixels.decode()])


class SetDecoder:
    """The damaged pictures of the set are refused as the real decoder refuses them."""

    def __init__(self) -> None:
        self.damaged = {f"{c['id']}/{i}" for c in CASES for i, p in enumerate(c["photos"]) if p.get("damaged")}

    def decode(self, data: bytes) -> DecodedImage:
        if data.decode() in self.damaged:
            raise InvalidImageException()
        return DecodedImage(100, 100, data)


def _payload(case: dict) -> dict:
    frames = [base64.b64encode(f"{case['id']}/{i}".encode()).decode() for i in range(len(case["photos"]))]
    body = {"external_user_id": case["id"], "full_name": "Made Up", "group_id": "site-1"}
    return {**body, "frames": frames} if len(frames) > 1 else {**body, "image": frames[0]}


class TestEnrollmentQualitySet:
    """
    @class TestEnrollmentQualitySet
    @story US-API01-015
    @subtask ST-API01-015-IN-01
    In plain words: the labelled cases of the set go through the enrol call; the codes and the stored rows are checked.
    """

    def test_codes_on_labelled_pictures(self):
        """
        @tc TC-API01-015-P01
        @story US-API01-015
        """
        wrong, stored_on_refusal = [], []
        for case in CASES:
            kit = build(gate=ProfileGateService(SetFigures()), decoder=SetDecoder(), live_ok=not case.get("spoof"))
            response = kit.enrol(payload=_payload(case))
            got = "OK" if response.status_code == 200 else response.json()["error"]["code"]
            if got != case["expected"]:
                wrong.append((case["id"], case["expected"], got))
            if got != "OK" and (kit.employees.rows or kit.templates.rows):
                stored_on_refusal.append(case["id"])
        assert wrong == [] and stored_on_refusal == []

    def test_the_set_covers_every_gate_code_and_the_first_good_case_enrols(self):
        """
        @tc TC-API01-015-P02
        @story US-API01-015
        """
        wanted = {"OK", "TOO_BLURRY", "TOO_DARK", "TOO_BRIGHT", "ROAMING_TOO_FAR", "FACE_OFF_CENTER", "HEAD_TURNED_AWAY", "HEAD_TILTED_AWAY",
                  "HEAD_TILTED_ROLL", "NO_FACE", "MULTIPLE_FACES", "INVALID_IMAGE", "SPOOF_DETECTED_PASSIVE_PAD"}
        assert wanted <= {c["expected"] for c in CASES}
        kit = build(gate=ProfileGateService(SetFigures()), decoder=SetDecoder())
        assert kit.enrol(payload=_payload(next(c for c in CASES if c["expected"] == "OK"))).status_code == 200 and len(kit.employees.rows) == 1

    @pytest.mark.parametrize("case", [c for c in CASES if c["expected"] == "OK"], ids=lambda c: c["name"])
    def test_every_good_case_is_enrolled_with_one_current_face(self, case):
        """
        @tc -
        @story US-API01-015
        """
        kit = build(gate=ProfileGateService(SetFigures()), decoder=SetDecoder())
        assert kit.enrol(payload=_payload(case)).status_code == 200
        assert len(kit.templates.current(next(iter(kit.employees.rows.values())).id)) == 1
