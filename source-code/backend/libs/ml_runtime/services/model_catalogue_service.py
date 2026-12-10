"""
@file     libs/ml_runtime/services/model_catalogue_service.py
@module   Device API: model catalogue
@description
  The list of the face models the device API uses and the platform parameters that steer it, as plain data for the console.
  In plain words: names the four model files with their job, version, licence, source and SHA-256, and lists the default numbers of the picture gate, the match and the live-person check; nothing here changes anything.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@pseudo-source none (R82)
@lld-synced v0.1
@status   built
@story    US-PLT05-001
@subtask  ST-PLT05-001-BE-01
"""
from typing import Any

MODELS: tuple[dict[str, str], ...] = (
    {"role": "Finds the face and its five landmark points", "name": "YuNet", "file": "face_detection_yunet_2023mar.onnx", "version": "2023 March",
     "licence": "MIT", "source": "OpenCV Zoo", "sha256": "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"},
    {"role": "Makes the face template (512 numbers) from the straightened 112 by 112 face", "name": "AuraFace-v1 (glintr100)", "file": "glintr100.onnx", "version": "auraface-v1-r100-512d",
     "licence": "Apache-2.0", "source": "fal / AuraFace-v1", "sha256": "a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60"},
    {"role": "Live-person check on the face cut at 2.7 times", "name": "MiniFASNetV2", "file": "MiniFASNetV2.onnx", "version": "V2",
     "licence": "Apache-2.0", "source": "yakhyo / face-anti-spoofing", "sha256": "b32929adc2d9c34b9486f8c4c7bc97c1b69bc0ea9befefc380e4faae4e463907"},
    {"role": "Live-person check on the face cut at 4.0 times", "name": "MiniFASNetV1SE", "file": "MiniFASNetV1SE.onnx", "version": "V1SE",
     "licence": "Apache-2.0", "source": "yakhyo / face-anti-spoofing", "sha256": "ebab7f90c7833fbccd46d3a555410e78d969db5438e169b6524be444862b3676"},
)


def _item(name: str, value: Any, meaning: str) -> dict[str, Any]:
    return {"name": name, "value": value, "meaning": meaning}


class ModelCatalogueService:
    """
    @class ModelCatalogueService
    @story US-PLT05-001
    @subtask ST-PLT05-001-BE-01
    In plain words: `describe` gives the mode (real models or stand-ins), the four models and the groups of default parameters; every figure is read from the settings, none is typed twice.
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-01 | no contract | no owasp
    """

    def __init__(self, stand_ins: bool, models: Any, recognition: Any, presence: Any, enrolment: Any, liveness: Any, max_image_megabytes: int) -> None:
        self._stand_ins, self._m, self._r, self._p, self._e, self._l, self._mb = stand_ins, models, recognition, presence, enrolment, liveness, max_image_megabytes

    def describe(self) -> dict[str, Any]:
        r, p, e, l_, m = self._r, self._p, self._e, self._l, self._m
        groups = [
            {"title": "Match", "items": [
                _item("Default match threshold", r.default_threshold, "Cosine similarity at or above this counts as the same person (higher is stricter)."),
                _item("Lowest threshold allowed", r.platform_min_threshold, "No tenant or caller can go below this."),
                _item("Candidates returned by identify", r.top_k_default, "How many near matches identify lists by default."),
                _item("Most candidates a caller may ask for", r.top_k_limit, "The upper limit."),
                _item("Faces scanned exactly up to", r.exact_scan_limit, "Above this many faces in a tenant the search uses the index."),
            ]},
            {"title": "Picture gate (checks and identify)", "items": [
                _item("Smallest face height", f"{p.min_height_pct} % of the picture, at least {p.min_height_px} px", "A smaller face is refused as too far (ROAMING_TOO_FAR)."),
                _item("Largest distance from the centre", f"{p.max_centre_offset_pct} %", "A face further off centre is refused (FACE_OFF_CENTER)."),
                _item("Largest head turn (yaw)", f"{p.max_yaw} degrees", "More than this is refused (HEAD_TURNED_AWAY)."),
                _item("Largest head nod (pitch)", f"{p.max_pitch} degrees", "More than this is refused."),
                _item("Largest head tilt (roll)", f"{p.max_roll} degrees", "More than this is refused."),
                _item("Smallest face confidence", p.min_confidence, "A less sure detection is refused."),
            ]},
            {"title": "Enrolment quality", "items": [
                _item("Smallest face height", f"{e.min_face_height_pct} % of the picture, at least {e.min_face_height_px} px", "Enrolment asks a little more than a check."),
                _item("Smallest sharpness", e.min_sharpness, "A blurrier picture is refused (TOO_BLURRY)."),
                _item("Brightness range", f"{e.min_brightness} to {e.max_brightness}", "Outside this the picture is too dark or too bright."),
                _item("Largest head turn (yaw)", f"{e.max_yaw} degrees", "More than this is refused."),
                _item("Largest second face", f"{e.max_second_face_pct} % of the main face", "A bigger second face is refused (more than one person)."),
            ]},
            {"title": "Live-person check", "items": [
                _item("Frames in one call", f"{l_.frames_min} to {l_.frames_max}", "A burst needs at least the lower number of frames of the same size."),
                _item("Single-photo pass mark", l_.single_pass_min, "The live score needed when only one photo is sent."),
                _item("Challenge lifetime", f"{l_.challenge_life_seconds} seconds", "How long an issued challenge stays valid."),
                _item("Spoof alert", f"{l_.spoof_alert_threshold} in {l_.spoof_alert_window_seconds} seconds", "Spoof attempts that raise an alert for a tenant."),
            ]},
            {"title": "Pictures", "items": [
                _item("Longest side read", f"{m.max_image_side} px", "A larger picture is reduced to this before it is measured."),
                _item("Largest picture", f"{self._mb} MB", "A bigger upload is refused."),
            ]},
        ]
        return {"mode": "stand_in" if self._stand_ins else "real", "models": [dict(x) for x in MODELS], "groups": groups,
                "note": "These are the platform defaults. A tenant's saved policy does not yet change the picture gate or the live-person check in the device API."}
