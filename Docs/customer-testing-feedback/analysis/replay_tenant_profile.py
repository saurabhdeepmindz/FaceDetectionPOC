"""
Acceptance replay (R133). Runs the customer's original photos through the REAL gate, single-photo live-person check and matcher of the service with
(a) the platform standard values and (b) the tenant values of the "phones" preset, and prints the counts.
Needs: the photos downloaded by map.py/run2.py into orig/ (customer data, never committed), the models in source-code/models, the project venv.
Usage (from the folder that holds cells.json and orig/):  PYTHONPATH=<backend> <backend>/.venv/Scripts/python.exe replay_tenant_profile.py
Read-only: it writes nothing but results_replay.json next to itself.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path("d:/Saurabh Verma/COE/FaceDetectionPOC/source-code")
sys.path.insert(0, str(ROOT / "backend"))
M = ROOT / "models"
from config.liveness import LivenessSettings  # noqa: E402
from libs.liveness.ports.live_person_check_port import LivenessInput  # noqa: E402
from libs.liveness.services.single_photo_liveness_service import SinglePhotoLivenessService  # noqa: E402
from libs.ml_runtime.services.aligned_face_embedder_service import AlignedFaceEmbedderService  # noqa: E402
from libs.ml_runtime.services.auraface_embedder_service import AuraFaceEmbedderService  # noqa: E402
from libs.ml_runtime.services.face_crop_live_person_service import FaceCropLivePersonService  # noqa: E402
from libs.ml_runtime.services.landmark_head_pose_service import LandmarkHeadPoseService  # noqa: E402
from libs.ml_runtime.services.low_light_enhancer_service import LowLightEnhancerService  # noqa: E402
from libs.ml_runtime.services.model_integrity_service import ModelIntegrityService  # noqa: E402
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService  # noqa: E402
from libs.ml_runtime.services.opencv_picture_stats_service import OpenCvPictureStatsService  # noqa: E402
from libs.ml_runtime.services.solvepnp_head_pose_service import SolvePnpHeadPoseService  # noqa: E402
from libs.ml_runtime.services.yunet_face_detector_service import YuNetFaceDetectorService  # noqa: E402
from libs.pipeline.policies.gate_profile_policy import GateProfilePolicy  # noqa: E402
from libs.pipeline.services.image_figures_service import ImageFiguresService  # noqa: E402
from libs.pipeline.services.profile_gate_service import ProfileGateService  # noqa: E402

PRESET = {"match_threshold": 0.50, "min_face_px": 60, "max_head_angle_deg": 35, "liveness_threshold": 0.50,
          "min_face_height_percent": 15, "max_centre_offset_percent": 35, "max_yaw_deg": 35, "max_pitch_deg": 35, "max_roll_deg": 25}
LIMITS = {k: PRESET[k] for k in ("min_face_height_percent", "max_centre_offset_percent", "max_yaw_deg", "max_pitch_deg", "max_roll_deg")}

integ = ModelIntegrityService(M / "models.manifest.json", M)
det = YuNetFaceDetectorService(M / "face_detection_yunet_2023mar.onnx", integ)
pose = SolvePnpHeadPoseService(LandmarkHeadPoseService())
live_model = FaceCropLivePersonService(det, (M / "MiniFASNetV2.onnx", M / "MiniFASNetV1SE.onnx"), integ, low_light=LowLightEnhancerService(),
                                       dim_below=LivenessSettings().low_light_face_brightness)
gate = ProfileGateService(ImageFiguresService(det, pose, OpenCvPictureStatsService()))
single = SinglePhotoLivenessService(live_model)
emb = AlignedFaceEmbedderService(det, AuraFaceEmbedderService(M / "glintr100.onnx", integ, model_version="x"))
dec = OpenCvImageDecoderService(max_side=1280)
cells = json.load(open("cells.json"))
E, S = cells["Enrollment - Errors"][1:], cells["Search - Errors"][1:]


def judge(path, profile, pass_mark):
    image = dec.decode(open(path, "rb").read())
    verdict = gate.assess([image], profile)
    if not verdict.passed:
        return verdict.code, image
    live = single.check(LivenessInput([image], pass_mark=pass_mark))
    return (None if live.is_live else "SPOOF_DETECTED_PASSIVE_PAD"), image


def run(label, profile, pass_mark, line):
    enrol = {}
    for r in E:
        enrol[r[2]] = judge(f"orig/enrol_{r[2]}.jpg", profile, pass_mark)[0]
    ok = sum(v is None for v in enrol.values())
    refused = {}
    for v in enrol.values():
        if v:
            refused[v] = refused.get(v, 0) + 1
    print(f"\n== {label} ==\nENROL: of {len(E)} refused by the customer's run, {ok} would now pass; still refused: {refused}")
    # search: the 59 probes against the 59 enrolled photos of the same sheet (the gallery of the test)
    gallery = {}
    for r in S:
        code, image = judge(f"orig/enrolled_{r[2]}.jpg", GateProfilePolicy().enrol_profile(), None)
        gallery[r[2]] = emb.embed(image).vector if code is None or True else None
    refused_before = sum(1 for r in S if r[5] is not None)
    passed, found, wrong, nobody = 0, 0, 0, 0
    for r in S:
        code, image = judge(f"orig/probe_{r[2]}.jpg", profile, pass_mark)
        if code is not None:
            continue
        passed += 1
        v = np.asarray(emb.embed(image).vector, dtype=float)
        v /= np.linalg.norm(v)
        sims = {k: float(v @ (np.asarray(g, dtype=float) / np.linalg.norm(g))) for k, g in gallery.items()}
        best = max(sims, key=sims.get)
        if sims[best] < line:
            nobody += 1
        elif best == r[2]:
            found += 1
        else:
            wrong += 1
    print(f"SEARCH: {passed} of {len(S)} probes pass the gate and live check ({refused_before} were refused before); right person found {found}, nobody found {nobody}, WRONG person {wrong} (line {line})")
    return {"label": label, "enrol_pass": ok, "enrol_refused": refused, "search_pass": passed, "found": found, "nobody": nobody, "wrong": wrong}


out = [run("PLATFORM STANDARD (R132 behaviour)", GateProfilePolicy().with_saved(None, None), None, 0.42),
       run("TENANT PRESET: phones", GateProfilePolicy().with_saved(PRESET["min_face_px"], PRESET["max_head_angle_deg"], LIMITS), PRESET["liveness_threshold"], PRESET["match_threshold"])]
json.dump(out, open("results_replay.json", "w"), indent=1)
