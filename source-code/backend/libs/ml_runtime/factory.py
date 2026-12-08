"""
@file     libs/ml_runtime/factory.py
@module   Platform security
@description
  Builds the picture decoder and the face embedder from the model settings.
  In plain words: the one place that chooses the real model classes; nothing else names them.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/factory.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-03
"""
from config.models import ModelSettings
from libs.ml_runtime.services.auraface_embedder_service import AuraFaceEmbedderService
from libs.ml_runtime.services.model_integrity_service import ModelIntegrityService
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService


class MlFactory:
    """
    @class MlFactory
    @story US-API01-004
    @subtask ST-API01-004-BE-03
    In plain words: `image_decoder()` and `face_embedder()` return the real services made from the settings. Neither loads a library
    until first use, so building them is cheap and never fails; a missing library or model file fails closed (503) when called.
    @dependencies ModelSettings, OpenCvImageDecoderService, AuraFaceEmbedderService, ModelIntegrityService
    Class RTM: US-API01-004 | ST-API01-004-BE-03 | no contract
    """

    def __init__(self, settings: ModelSettings | None = None) -> None:
        self._settings = settings or ModelSettings()

    def image_decoder(self) -> OpenCvImageDecoderService:
        """
        @method MlFactory.image_decoder
        @story US-API01-004
        """
        return OpenCvImageDecoderService(max_side=self._settings.max_image_side)

    def face_embedder(self) -> AuraFaceEmbedderService:
        """
        @method MlFactory.face_embedder
        @story US-API01-004
        """
        s = self._settings
        return AuraFaceEmbedderService(model_path=s.embedder_path, integrity=ModelIntegrityService(), model_version=s.embedder_version)
