"""
@file     libs/ml_runtime/services/test_surround_signals.py
@module   Device API: live person
@description
  Tests of the two signals added in R109: the ring ratio and the repeating-pattern strength.
  In plain words: a face that moves together with its border gives a ratio near 1, a head against a still background a small one; a photographed screen grid gives a very large pattern strength and plain noise or a blur a small one.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R109)
@lld-synced v0.2
@status   built
@story    US-API03-020
@subtask  ST-API03-020-BE-01
"""
import numpy
import pytest

from libs.ml_runtime import OpenCvBurstSignalsService
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

SIZE = 320
RNG = numpy.random.default_rng(7)


def picture(pixels):
    return DecodedImage(SIZE, SIZE, numpy.stack([pixels] * 3, axis=2).astype(numpy.uint8))


def natural():
    """Smooth content with a little noise: a stand-in for skin and background."""
    y, x = numpy.mgrid[:SIZE, :SIZE]
    base = 120 + 40 * numpy.sin(x / 23.0) * numpy.cos(y / 31.0) + RNG.normal(0, 3, (SIZE, SIZE))
    return base.clip(0, 255)


def flow_with(inside: float, outside: float):
    def make(_before, _after):
        field = numpy.zeros((SIZE, SIZE, 2), dtype=numpy.float32)
        field[..., 0] = outside
        field[int(SIZE * 0.25):int(SIZE * 0.75), int(SIZE * 0.25):int(SIZE * 0.75), 0] = inside
        return field
    return make


def signals(flow, frames):
    return OpenCvBurstSignalsService(flow=flow).burst_signals([picture(f) for f in frames])


class TestRingRatio:
    def test_a_face_that_moves_with_its_border_gives_a_ratio_near_one(self):
        """@tc TC-API03-020-P01"""
        assert signals(flow_with(2.0, 2.0), [natural(), natural()]).ring_ratio == pytest.approx(1.0, abs=0.02)

    def test_a_head_against_a_still_background_gives_a_small_ratio(self):
        """@tc TC-API03-020-P02"""
        assert signals(flow_with(2.0, 0.1), [natural(), natural()]).ring_ratio < 0.1

    def test_no_movement_in_the_face_means_no_ratio(self):
        """@tc TC-API03-020-P03"""
        assert signals(flow_with(0.0, 3.0), [natural(), natural()]).ring_ratio == 0.0

    def test_the_ratio_is_capped(self):
        """@tc TC-API03-020-P04"""
        assert signals(flow_with(0.5, 40.0), [natural(), natural()]).ring_ratio == 2.0


class TestPatternStrength:
    def _grid(self, period):
        y, x = numpy.mgrid[:SIZE, :SIZE]
        return (natural() + 25 * numpy.sin(2 * numpy.pi * x / period) * numpy.sin(2 * numpy.pi * y / period)).clip(0, 255)

    @pytest.mark.parametrize("period", [3, 4, 6])
    def test_a_photographed_screen_grid_gives_a_very_large_number(self, period):
        """@tc TC-API03-020-P05"""
        assert signals(flow_with(1.0, 1.0), [self._grid(period)] * 2).moire > 30.0

    def test_plain_content_noise_and_blur_give_a_small_number(self):
        """@tc TC-API03-020-P06"""
        import cv2

        for pixels in (natural(), natural() + RNG.normal(0, 10, (SIZE, SIZE)), cv2.GaussianBlur(natural().astype(numpy.float32), (0, 0), 1.5)):
            assert signals(flow_with(1.0, 1.0), [pixels.clip(0, 255)] * 2).moire < 20.0

    def test_every_photo_must_show_the_pattern(self):
        """@tc TC-API03-020-P07"""
        assert signals(flow_with(1.0, 1.0), [self._grid(4), natural()]).moire < 20.0

    def test_a_tiny_picture_gives_zero_and_never_an_error(self):
        """@tc TC-API03-020-S02"""
        small = DecodedImage(20, 20, numpy.zeros((20, 20, 3), dtype=numpy.uint8))
        assert OpenCvBurstSignalsService(flow=lambda a, b: numpy.zeros((20, 20, 2), dtype=numpy.float32)).burst_signals([small, small]).moire == 0.0
