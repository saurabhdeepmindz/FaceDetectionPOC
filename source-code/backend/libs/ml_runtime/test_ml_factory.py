"""
@file     libs/ml_runtime/test_ml_factory.py
@module   Platform security
@description
  Tests of the model settings and the factory.
  In plain words: the settings have safe defaults and the factory builds both services without loading a library.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/test_ml_factory.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-03
"""
import pytest
from pydantic import ValidationError

from config.models import ModelSettings
from libs.common import ServiceUnavailableException
from libs.ml_runtime.factory import MlFactory
from libs.ml_runtime.services.auraface_embedder_service import AuraFaceEmbedderService
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService


class TestMlFactory:
    """
    @class TestMlFactory
    @story US-API01-004
    @subtask ST-API01-004-BE-03
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_defaults_are_safe(self):
        """
        @tc -
        @story US-API01-004
        """
        s = ModelSettings()
        assert (s.embedder_path, s.embedder_version, s.max_image_side) == (None, "auraface-v1-r100-512d", 1280)

    def test_settings_read_the_environment_and_refuse_bad_values(self, monkeypatch):
        """
        @tc -
        @story US-API01-004
        """
        monkeypatch.setenv("FDAPI_MODEL_MAX_IMAGE_SIDE", "960")
        assert ModelSettings().max_image_side == 960
        monkeypatch.setenv("FDAPI_MODEL_MAX_IMAGE_SIDE", "10")
        with pytest.raises(ValidationError):
            ModelSettings()

    def test_the_factory_builds_both_services_with_the_settings(self):
        """
        @tc -
        @story US-API01-004
        """
        factory = MlFactory(ModelSettings(max_image_side=640, embedder_version="v-test"))
        assert isinstance(factory.image_decoder(), OpenCvImageDecoderService)
        assert isinstance(factory.face_embedder(), AuraFaceEmbedderService)

    def test_a_missing_model_fails_closed_only_when_used(self):
        """
        @tc -
        @story US-API01-004
        """
        import numpy

        from libs.ml_runtime import DecodedImage

        embedder = MlFactory(ModelSettings()).face_embedder()
        with pytest.raises(ServiceUnavailableException):
            embedder.embed(DecodedImage(4, 4, numpy.zeros((4, 4, 3), dtype=numpy.uint8)))


class TestHeadPoseMethod:
    def test_the_3d_fit_is_the_default_and_the_simple_estimate_can_be_chosen(self, monkeypatch):
        """@tc TC-API04-008-P09"""
        assert ModelSettings().head_pose_method == "pnp"
        monkeypatch.setenv("FDAPI_MODEL_HEAD_POSE_METHOD", "landmarks")
        assert ModelSettings().head_pose_method == "landmarks"

    def test_a_wrong_method_name_stops_start_up(self, monkeypatch):
        """@tc TC-API04-008-S03"""
        monkeypatch.setenv("FDAPI_MODEL_HEAD_POSE_METHOD", "magic")
        with pytest.raises(ValueError):
            ModelSettings()

    def test_the_real_parts_use_the_3d_fit_unless_the_simple_estimate_is_chosen(self):
        """@tc TC-API04-008-P10"""
        from apps.recognition_api.runtime.pipeline_wiring import real_parts
        from libs.liveness import ChallengeService
        from libs.ml_runtime import SolvePnpHeadPoseService

        class Store:
            def put(self, *a): ...
            def take(self, *a): return None

        gate = real_parts(ModelSettings(), ChallengeService(Store()))[3]
        assert isinstance(gate._figures._pose, SolvePnpHeadPoseService)
        plain = real_parts(ModelSettings(head_pose_method="landmarks"), ChallengeService(Store()))[3]
        assert not isinstance(plain._figures._pose, SolvePnpHeadPoseService)


class TestLowLightWiring:
    def test_the_real_live_person_model_gets_the_lift_unless_it_is_switched_off(self, monkeypatch):
        """@tc TC-API03-017-P15"""
        from apps.recognition_api.runtime.pipeline_wiring import real_parts
        from libs.liveness import ChallengeService
        from libs.ml_runtime import LowLightEnhancerService

        class Store:
            def put(self, *a): ...
            def take(self, *a): return None

        live = real_parts(ModelSettings(), ChallengeService(Store()))[2]
        model = live._checker._burst._model
        assert isinstance(model._low_light, LowLightEnhancerService) and model._dim_below == 78.0
        monkeypatch.setenv("FDAPI_LIVENESS_LOW_LIGHT_ENABLED", "false")
        off = real_parts(ModelSettings(), ChallengeService(Store()))[2]._checker._burst._model
        assert off._low_light is None
