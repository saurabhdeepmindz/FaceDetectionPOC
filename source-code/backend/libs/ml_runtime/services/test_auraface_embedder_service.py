"""
@file     libs/ml_runtime/services/test_auraface_embedder_service.py
@module   Platform security
@description
  Tests of the AuraFace embedder with a stand-in model session.
  In plain words: shape, length one, same picture same template, refused inputs, a missing or changed model fails closed. The real model file is not available here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/services/test_auraface_embedder_service.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-12
"""

import numpy
import pytest

from libs.common import ServiceUnavailableException
from libs.ml_runtime import DecodedImage, ModelIntegrityException
from libs.ml_runtime.services.auraface_embedder_service import AuraFaceEmbedderService


class Input:
    name = "input.1"


class Session:
    def __init__(self, vector=None) -> None:
        self.vector, self.blobs = vector if vector is not None else numpy.arange(1, 513, dtype=numpy.float32), []

    def get_inputs(self):
        return [Input()]

    def run(self, names, feed):
        self.blobs.append(feed["input.1"])
        return [self.vector[None, :]]


def picture(shape=(300, 200, 3), fill=100):
    return DecodedImage(shape[1], shape[0], numpy.full(shape, fill, dtype=numpy.uint8))


class TestAuraFaceEmbedder:
    """
    @class TestAuraFaceEmbedder
    @story US-API01-004
    @subtask ST-API01-004-BE-12
    In plain words: the tests of the AuraFace embedder.
    """

    def test_template_has_512_numbers_of_length_one_and_the_model_version(self):
        """
        @tc TC-API01-004-J01
        @story US-API01-004
        """
        session = Session()
        out = AuraFaceEmbedderService(session=session).embed(picture())
        assert len(out.vector) == 512 and out.model_version == "auraface-v1-r100-512d"
        assert abs(sum(v * v for v in out.vector) - 1.0) < 1e-9 and out.vector[1] > out.vector[0]
        assert session.blobs[0].shape == (1, 3, 112, 112) and float(session.blobs[0].max()) <= 1.0 and float(session.blobs[0].min()) >= -1.0

    def test_same_picture_same_template_and_channels_are_swapped(self):
        """
        @tc TC-API01-004-P01
        @story US-API01-004
        """
        svc = AuraFaceEmbedderService(session=Session())
        assert svc.embed(picture()) == svc.embed(picture())
        coloured = numpy.zeros((10, 10, 3), dtype=numpy.uint8)
        coloured[:, :, 0] = 255  # blue in a blue-green-red picture
        session = Session()
        AuraFaceEmbedderService(session=session).embed(DecodedImage(10, 10, coloured))
        assert float(session.blobs[0][0, 2].mean()) == 1.0 and float(session.blobs[0][0, 0].mean()) == -1.0

    @pytest.mark.parametrize("bad", [DecodedImage(1, 1, b"bytes"), picture((10, 10, 1)), DecodedImage(0, 0, numpy.zeros((0, 5, 3), dtype=numpy.uint8)),
                                     DecodedImage(1, 1, numpy.zeros((10, 10), dtype=numpy.uint8))])
    def test_a_picture_that_is_not_colour_pixels_is_refused(self, bad):
        """
        @tc TC-API01-004-P02
        @story US-API01-004
        """
        with pytest.raises(ValueError):
            AuraFaceEmbedderService(session=Session()).embed(bad)

    @pytest.mark.parametrize("vector", [numpy.zeros(512, dtype=numpy.float32), numpy.ones(128, dtype=numpy.float32), numpy.full(512, numpy.nan, dtype=numpy.float32)])
    def test_a_bad_model_output_is_refused(self, vector):
        """
        @tc TC-API01-004-S01
        @story US-API01-004
        """
        with pytest.raises(ValueError):
            AuraFaceEmbedderService(session=Session(vector)).embed(picture())

    def test_a_missing_or_changed_model_fails_closed(self, tmp_path):
        """
        @tc TC-API01-004-S02
        @story US-API01-004
        @owasp A08 AC-SEC-PLT-24
        """
        with pytest.raises(ServiceUnavailableException):
            AuraFaceEmbedderService().embed(picture())
        with pytest.raises(ServiceUnavailableException):
            AuraFaceEmbedderService(tmp_path / "missing.onnx").embed(picture())
        model = tmp_path / "auraface.onnx"
        model.write_bytes(b"not a model")

        class Changed:
            def verify_file(self, path):
                raise ModelIntegrityException("checksum differs")

        with pytest.raises(ServiceUnavailableException):
            AuraFaceEmbedderService(model, integrity=Changed()).embed(picture())
        with pytest.raises(ServiceUnavailableException):  # a file that is not a model
            AuraFaceEmbedderService(model).embed(picture())
