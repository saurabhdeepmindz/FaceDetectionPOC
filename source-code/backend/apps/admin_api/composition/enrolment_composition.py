"""
@file     apps/admin_api/composition/enrolment_composition.py
@module   Admin API
@description
  Builds the enrolment pipeline used by the console's single-photo and bulk photo uploads.
  In plain words: joins the same quality gate, live-person check, face embedder, duplicate guard and tenant policy as the device API so console photo uploads and bulk uploads enrol real employees; fails closed (returns None) when real model files are not present on disk.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-001, US-TEN03-004
@subtask  ST-TEN03-001-BE-06
@contract C-TEN03-01, C-TEN03-03
@owasp   A01 A04 A08 AC-SEC-TEN-10-01
"""
import logging
import time
import uuid
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import Any

from config.liveness import LivenessSettings
from config.models import ModelSettings
from config.recognition import RecognitionSettings
from config.security_settings import SecuritySettings
from libs.cache import RedisChallengeStoreService
from libs.common import TenantScope
from libs.database import UnitOfWorkService
from libs.employees import DatabaseEmployeeRepository, DatabaseFaceTemplateRepository, EnrollmentService
from libs.liveness import (
    BurstLivenessService,
    ChallengeService,
    InfraredHookService,
    LivenessCheckService,
    SinglePhotoLivenessService,
)
from libs.ml_runtime import (
    AlignedFaceEmbedderService,
    AuraFaceEmbedderService,
    FaceCropLivePersonService,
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
    CheckLogDatabaseRepository,
    DefaultPolicyReader,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
    FakeLivePerson,
    FakePresenceGate,
    GateProfilePolicy,
    ImageFiguresService,
    LivePersonStageService,
    ProfileGateService,
    TenantCheckPolicy,
)
from libs.policy import (
    GroupGateLimitDatabaseRepository,
    GroupGateLimitService,
    PolicyService,
    PolicyValueDatabaseRepository,
)
from libs.recognition import DatabaseVectorSearchRepository, DuplicateFaceService
from libs.usage import UsageCounterDatabaseRepository

LOG = logging.getLogger("fdapi.admin_enrolment")
MODEL_FILES = ("face_detection_yunet_2023mar.onnx", "glintr100.onnx", "MiniFASNetV2.onnx", "MiniFASNetV1SE.onnx")
KEEP_SECONDS = 30.0
PROFILE_FIELDS = {
    "min_height_pct": "min_face_height_pct",
    "min_height_px": "min_face_height_px",
    "max_centre_offset_pct": "max_center_offset_pct",
    "max_yaw": "max_yaw",
    "max_pitch": "max_pitch",
    "max_roll": "max_roll",
}


class _SavedConsolePolicyReader:
    """Reads each tenant's saved policy and group gate limits (30s cache) with platform defaults as fallback."""

    def __init__(self, values_for: Callable[[uuid.UUID], Any], group_limits_for: Callable[[uuid.UUID], Any],
                 base: DefaultPolicyReader) -> None:
        self._values_for, self._group_limits_for, self._base = values_for, group_limits_for, base
        self._seen: dict[str, tuple[float, Any]] = {}
        self._groups: dict[str, tuple[float, dict[str, dict[str, float]]]] = {}

    async def prepare(self, tenant_id: str) -> None:
        now = time.monotonic()
        held_g = self._groups.get(tenant_id)
        if held_g is None or now - held_g[0] >= KEEP_SECONDS:
            try:
                self._groups[tenant_id] = (now, await self._group_limits_for(uuid.UUID(tenant_id)))
            except Exception:  # noqa: BLE001 - a failed read falls back to last/default limits
                LOG.warning("console group gate limits read failed; using last or default limits")
                self._groups[tenant_id] = (now - KEEP_SECONDS + 5.0, held_g[1] if held_g else {})
        held = self._seen.get(tenant_id)
        if held is not None and now - held[0] < KEEP_SECONDS:
            return
        try:
            values = await self._values_for(uuid.UUID(tenant_id))
        except Exception:  # noqa: BLE001 - a failed read falls back to last/default values
            LOG.warning("console saved policy read failed; using last or default policy")
            self._seen[tenant_id] = (now - KEEP_SECONDS + 5.0, held[1] if held else None)
            return
        self._seen[tenant_id] = (now, values)

    def _values(self, tenant_id: str) -> Any:
        held = self._seen.get(tenant_id)
        return held[1] if held else None

    def read(self, tenant_id: str) -> TenantCheckPolicy:
        values = self._values(tenant_id)
        base = self._base.read(tenant_id)
        if values is None:
            return base
        return replace(base, threshold=float(values.match_threshold), min_face_px=int(values.min_face_px),
                       max_head_angle_deg=int(values.max_head_angle_deg))

    def profile_for(self, tenant_id: str) -> Any:
        values = self._values(tenant_id)
        if values is None:
            return None
        limits = getattr(values, "gate_limits", None)  # R133: the limits the tenant set for itself (face height, centre, yaw, pitch, roll)
        return GateProfilePolicy().with_saved(int(values.min_face_px), int(values.max_head_angle_deg), limits() if callable(limits) else None)

    def pass_mark_for(self, tenant_id: str) -> float | None:
        values = self._values(tenant_id)
        return None if values is None else float(values.liveness_threshold)

    def profile_overrides(self, tenant_id: str, group_id: str | None) -> dict[str, float]:
        held = self._groups.get(tenant_id)
        mine = held[1].get(group_id) if held is not None and isinstance(group_id, str) else None
        if not mine:
            return {}
        return {PROFILE_FIELDS[k]: (int(v) if k == "min_height_px" else float(v)) for k, v in mine.items() if k in PROFILE_FIELDS}


class EnrolmentComposition:
    """
    @class EnrolmentComposition
    @story US-TEN03-001, US-TEN03-004
    @subtask ST-TEN03-001-BE-06
    @contract C-TEN03-01, C-TEN03-03
    @owasp A01 A04 A08 AC-SEC-TEN-10-01
    In plain words: `build()` returns `(pipeline, warm_up)` for `admin_api` when real ONNX models (or dev stand-ins) are available, or `(None, None)` so photo endpoints fail closed with 503 and bulk jobs stay queued.
    @dependencies EnrollmentPipelineService, ModelIntegrityService, UnitOfWorkService
    Class RTM: US-TEN03-001, US-TEN03-004 | ST-TEN03-001-BE-06 | C-TEN03-01, C-TEN03-03 | A01 A04 A08 AC-SEC-TEN-10-01
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], cache: Any = None, metrics: Any = None,
                 models: ModelSettings | None = None) -> None:
        self._settings, self._factory, self._cache, self._metrics = settings, factory, cache, metrics
        self._models = models

    def build(self) -> tuple[EnrollmentPipelineService | None, Callable[[], None] | None]:
        """Builds the enrolment pipeline and optional background warm-up callable, or `(None, None)` if models are absent."""
        uow = UnitOfWorkService(self._factory)
        observer = None if self._metrics is None else self._metrics.observe_call
        records = CallRecordService(CheckLogDatabaseRepository(self._factory), UsageCounterDatabaseRepository(self._factory), uow, observer=observer)
        policy = _SavedConsolePolicyReader(
            PolicyService(uow, PolicyValueDatabaseRepository, None).values_for_checks,
            GroupGateLimitService(uow, GroupGateLimitDatabaseRepository, None).limits_for_checks,
            DefaultPolicyReader(RecognitionSettings().photos_per_check),
        )
        store = EnrollmentService(uow, DatabaseEmployeeRepository(), DatabaseFaceTemplateRepository())
        if self._settings.pipeline_stand_ins and self._settings.environment != "production":
            capture = CaptureStageService(FakeImageDecoder(), FakePresenceGate(), FakeLivePerson(), profile_for=policy.profile_for,
                                          pass_mark_for=policy.pass_mark_for, group_overrides_for=policy.profile_overrides)
            pipeline = EnrollmentPipelineService(EnrolRequirementPolicy(policy), capture, FakeFaceEmbedder(), store, records,
                                                 lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id), duplicates=None)
            return pipeline, None
        models = self._models if self._models is not None else ModelSettings()
        folder = Path(models.model_dir)
        if not all((folder / name).is_file() for name in (*MODEL_FILES, "models.manifest.json")):
            return None, None
        integrity = ModelIntegrityService(folder / "models.manifest.json", folder)
        detector = YuNetFaceDetectorService(folder / "face_detection_yunet_2023mar.onnx", integrity)
        pose: Any = LandmarkHeadPoseService()
        if models.head_pose_method == "pnp":
            pose = SolvePnpHeadPoseService(pose)
        recogniser = AuraFaceEmbedderService(folder / "glintr100.onnx", integrity, model_version=models.embedder_version)
        dim = LivenessSettings()
        live_model = FaceCropLivePersonService(
            detector,
            (folder / "MiniFASNetV2.onnx", folder / "MiniFASNetV1SE.onnx"),
            integrity,
            low_light=LowLightEnhancerService() if dim.low_light_enabled else None,
            dim_below=dim.low_light_face_brightness,
        )
        infrared = InfraredHookService(OpenCvInfraredStatsService())
        checker = LivenessCheckService(
            BurstLivenessService(live_model, OpenCvBurstSignalsService(), parallax=FaceParallaxService(detector)),
            SinglePhotoLivenessService(live_model),
            infrared,
        )
        challenges = ChallengeService(RedisChallengeStoreService(self._cache)) if self._cache is not None else None
        live = LivePersonStageService(checker, challenges, infrared)
        decoder = OpenCvImageDecoderService(max_side=models.max_image_side)
        gate = ProfileGateService(ImageFiguresService(detector, pose, OpenCvPictureStatsService()))
        embedder = AlignedFaceEmbedderService(detector, recogniser)
        capture = CaptureStageService(decoder, gate, live, profile_for=policy.profile_for,
                                      pass_mark_for=policy.pass_mark_for, group_overrides_for=policy.profile_overrides)
        duplicates = DuplicateFaceService(uow, DatabaseVectorSearchRepository())
        pipeline = EnrollmentPipelineService(EnrolRequirementPolicy(policy), capture, embedder, store, records,
                                             lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id), duplicates=duplicates)

        def warm_up() -> None:
            try:
                integrity.verify_all()
                detector.warm_up()
                recogniser.warm_up()
                live_model.warm_up()
                LOG.info("console enrolment models warmed up")
            except Exception:  # noqa: BLE001 - a failed warm-up leaves calls failing closed on first use; name only logged
                LOG.error("console enrolment model warm-up failed")

        return pipeline, warm_up
