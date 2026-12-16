"""
@file     apps/recognition_api/runtime/pipeline_wiring.py
@module   Platform runtime
@description
  Builds the enrol, verify and identify pipelines and the challenge service on the real database, with the model parts chosen by one setting.
  In plain words: the database, the keys, the limits and the logs are real; the picture decoder, face reader, live-person check, presence gate and policy
  are either the STAND-IN parts (`PIPELINE_STAND_INS=true`: repeatable made-up results, never a real face) or, later, the real models.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@pseudo-source none (R77 wiring)
@lld-synced v0.1
@status   built
@story    US-API01-001, US-API02-001
@subtask  ST-API01-001-BE-06
"""
from pathlib import Path
from typing import Any

from fastapi import FastAPI

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.runtime.capture_inspect_service import CaptureInspectService
from apps.recognition_api.runtime.readiness_wiring import install_readiness  # noqa: E402
from apps.recognition_api.runtime.saved_policy_reader import SavedPolicyReader
from apps.recognition_api.runtime.warm_up_service import WarmUpService
from config.liveness import LivenessSettings
from config.models import ModelSettings
from config.recognition import RecognitionSettings
from config.security_settings import SecuritySettings
from libs.cache import RedisChallengeStoreService, RedisTurnStoreService
from libs.common import TenantScope
from libs.database import UnitOfWorkService
from libs.employees import DatabaseEmployeeRepository, DatabaseFaceTemplateRepository, EnrollmentService
from libs.liveness import (
    BurstLivenessService,
    ChallengeService,
    HeadTurnChallengeService,
    HeadTurnCheckService,
    InfraredHookService,
    LivenessCheckService,
    SinglePhotoLivenessService,
)
from libs.ml_runtime import (
    AlignedFaceEmbedderService,
    AuraFaceEmbedderService,
    FaceCropLivePersonService,
    FaceCropperService,
    FaceParallaxService,
    FakeFaceEmbedder,
    FakeImageDecoder,
    LandmarkHeadPoseService,
    LowLightEnhancerService,
    ModelIntegrityService,
    OpenCvBurstSignalsService,
    OpenCvImageDecoderService,
    OpenCvInfraredStatsService,
    OpenCvPictureStatsService,
    SolvePnpHeadPoseService,
    YuNetFaceDetectorService,
)
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    CheckPipelineService,
    DefaultPolicyReader,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
    FakeLivePerson,
    FakePresenceGate,
    ImageFiguresService,
    LivenessOnlyPipelineService,
    LivePersonStageService,
    MultiFaceIdentifyService,
    ProfileGateService,
)
from libs.policy import GroupGateLimitDatabaseRepository, GroupGateLimitService, PolicyService, PolicyValueDatabaseRepository
from libs.presence_gate import FrameAnalysisService
from libs.recognition import DatabaseVectorSearchRepository, DuplicateFaceService, GroupSizeService, IdentifyService, VerifyService

STAND_IN_NOTE = "stand-in parts: made-up results, never a real face"


def install_pipelines(app: FastAPI, settings: SecuritySettings) -> list[str]:
    """
    Installs `app.state.pipelines` (enrol, verify, identify) and `app.state.challenges` when the database is wired.
    Returns what is still missing (empty when everything is installed). With `PIPELINE_STAND_INS=true` the model parts are stand-ins; otherwise they are the
    real models from the model folder (`FDAPI_MODEL_MODEL_DIR`), and a missing model file answers 503 on the call (fail closed).
    """
    state = app.state
    factory = getattr(state, "session_factory", None)
    if factory is None:
        return ["database"]
    uow = UnitOfWorkService(factory)
    metrics = getattr(state, "metrics", None)
    records = CallRecordService(state.check_log, state.usage_counter, uow, observer=None if metrics is None else metrics.observe_call)
    store_cache = getattr(state, "cache_store", None)
    challenges = ChallengeService(RedisChallengeStoreService(store_cache)) if store_cache is not None else None
    if settings.pipeline_stand_ins:
        decoder, embedder, live, gate = FakeImageDecoder(), FakeFaceEmbedder(), FakeLivePerson(), FakePresenceGate()
        analysis, turn_check, detector = None, None, None
    else:
        if challenges is None:
            return ["redis (the live-person challenge store)"]
        decoder, embedder, live, gate, analysis, warm, turn_check, detector = real_parts(ModelSettings(), challenges)
        state.warm_up = warm
    policy = SavedPolicyReader(PolicyService(uow, PolicyValueDatabaseRepository, None).values_for_checks, base=DefaultPolicyReader(RecognitionSettings().photos_per_check),
                               group_limits_for=GroupGateLimitService(uow, GroupGateLimitDatabaseRepository, None).limits_for_checks)
    capture = CaptureStageService(decoder, gate, live, profile_for=policy.profile_for, pass_mark_for=policy.pass_mark_for, group_overrides_for=policy.profile_overrides)
    store = EnrollmentService(uow, DatabaseEmployeeRepository(), DatabaseFaceTemplateRepository())
    search = DatabaseVectorSearchRepository()
    duplicates = None if settings.pipeline_stand_ins else DuplicateFaceService(uow, search)  # R105: the stand-in embeddings are not real faces
    enrol = EnrollmentPipelineService(EnrolRequirementPolicy(policy), capture, embedder, store, records,
                                      lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id), duplicates=duplicates)

    async def group_size(tenant_id: str, group_id: str) -> int:
        seen: dict[str, Any] = {}

        async def step(session: Any) -> None:
            seen["n"] = await search.group_size(session, TenantScope.for_tenant(tenant_id, "system"), group_id)

        await uow.run(TenantScope.for_tenant(tenant_id, "system"), [step])
        return int(seen["n"])

    turns = HeadTurnChallengeService(RedisTurnStoreService(store_cache)) if store_cache is not None and turn_check is not None and LivenessSettings().head_turn_enabled else None  # R106
    check = CheckPipelineService(live, policy, capture, embedder, VerifyService(uow, search), records,
                                 identifier=IdentifyService(uow, search, GroupSizeService(group_size)), turns=turns, turn_check=turn_check if turns else None)
    recognition = RecognitionSettings()
    multi = None if detector is None else MultiFaceIdentifyService(decoder, detector, FaceCropperService(), check, recognition.multi_face_max, recognition.multi_face_margin)  # R112
    state.pipelines = PipelineDependency(enrollment=enrol, verify=check, identify=check, liveness=LivenessOnlyPipelineService(capture, policy, records),
                                         complete=check if turns else None, multi=multi)
    if analysis is not None:
        state.inspect_frame = CaptureInspectService(capture, policy)  # the guide uses the gate and limits of the checks themselves
    state.call_records = records
    install_readiness(app, settings)
    if challenges is not None:
        state.challenges = challenges
    if settings.pipeline_stand_ins:
        state.stand_in_note = STAND_IN_NOTE
    return []


def real_parts(models: ModelSettings, challenges: ChallengeService) -> tuple[Any, Any, Any, Any, Any, Any, Any, Any]:
    """
    The real model parts: decoder, aligned face embedder (YuNet, then AuraFace), live-person stage (MiniFASNet pair on face crops, challenge store),
    the presence gate (YuNet figures), the frame analysis the inspect-frame route uses, the warm-up and (R106) the head-turn check. Every model file is checked against `models.manifest.json` of the model folder before it is loaded; a missing
    or changed file is a 503 on the first call, and the start-up check refuses the service when a file is listed but changed.
    """
    folder = Path(models.model_dir)
    integrity = ModelIntegrityService(folder / "models.manifest.json", folder)
    detector = YuNetFaceDetectorService(folder / "face_detection_yunet_2023mar.onnx", integrity)
    pose = LandmarkHeadPoseService()
    if models.head_pose_method == "pnp":
        pose = SolvePnpHeadPoseService(pose)  # R103: the 3D fit; the landmark estimate stays as its fallback
    recogniser = AuraFaceEmbedderService(folder / "glintr100.onnx", integrity, model_version=models.embedder_version)
    dim = LivenessSettings()
    model = FaceCropLivePersonService(detector, (folder / "MiniFASNetV2.onnx", folder / "MiniFASNetV1SE.onnx"), integrity,
                                      low_light=LowLightEnhancerService() if dim.low_light_enabled else None, dim_below=dim.low_light_face_brightness)  # R104
    infrared = InfraredHookService(OpenCvInfraredStatsService())
    checker = LivenessCheckService(BurstLivenessService(model, OpenCvBurstSignalsService(), parallax=FaceParallaxService(detector)), SinglePhotoLivenessService(model), infrared)
    live = LivePersonStageService(checker, challenges, infrared)
    decoder = OpenCvImageDecoderService(max_side=models.max_image_side)
    warm = WarmUpService({"face detector": detector.warm_up, "face model": recogniser.warm_up, "live-person models": model.warm_up})
    embedder = AlignedFaceEmbedderService(detector, recogniser)
    return (decoder, embedder, live,
            ProfileGateService(ImageFiguresService(detector, pose, OpenCvPictureStatsService())), FrameAnalysisService(decoder, detector, pose, integrity), warm,
            HeadTurnCheckService(detector, pose, embedder), detector)
