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
