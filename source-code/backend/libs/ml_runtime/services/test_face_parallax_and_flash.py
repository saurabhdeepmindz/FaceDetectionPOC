"""
@file     libs/ml_runtime/services/test_face_parallax_and_flash.py
@module   Device API: live person
@description
  Tests of the nose parallax measure and the flash-colour measure (R114), with a stand-in detector and made-up pictures.
  In plain words: a flat sheet that moves leaves the nose where the sheet puts it; a round head does not; a face that takes on the flash colour scores above zero and a picture that does not scores about zero.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R114)
@lld-synced v0.2
@status   built
@story    US-API03-021
@subtask  ST-API03-021-BE-02
"""
import numpy
import pytest

from libs.ml_runtime import DecodedImage, DetectedFace, FaceParallaxService, OpenCvBurstSignalsService

# left eye, right eye, nose, left mouth corner, right mouth corner (a frontal face, 100 pixels between the eyes)
FRONT = [(100.0, 100.0), (200.0, 100.0), (150.0, 150.0), (115.0, 200.0), (185.0, 200.0)]


class FakeDetector:
    def __init__(self, shapes):
        self._shapes, self._n = shapes, 0

    def detect(self, image):
        shape = self._shapes[self._n]
        self._n += 1
        return [] if shape is None else [DetectedFace(80, 80, 140, 140, 0.9, tuple(shape))]


def picture():
    return DecodedImage(10, 10, numpy.zeros((10, 10, 3), dtype=numpy.uint8))


def affine(points, scale_x=1.0, scale_y=1.0, shift=(0.0, 0.0), shear=0.0):
    return [(x * scale_x + y * shear + shift[0], y * scale_y + shift[1]) for x, y in points]


def measure(shapes):
    return FaceParallaxService(FakeDetector(shapes)).measure([picture() for _ in shapes])


class TestParallax:
    def test_a_flat_sheet_moving_leaves_no_nose_residual_however_it_is_turned_or_tilted(self):
        """@tc TC-API03-021-P01"""
        reading = measure([FRONT, affine(FRONT, scale_x=0.8, shift=(30.0, 5.0)), affine(FRONT, scale_x=0.7, scale_y=0.95, shift=(-20.0, 8.0), shear=0.1)])
        assert reading is not None and reading.value < 0.005 and reading.motion > 0.15

    def test_a_round_head_that_turns_moves_the_nose_differently(self):
        """@tc TC-API03-021-P02"""
        turned = affine(FRONT, scale_x=0.9, shift=(10.0, 0.0))
        turned[2] = (turned[2][0] + 14.0, turned[2][1])  # the nose sticks out and moves further than the flat points say
        reading = measure([FRONT, turned])
        assert reading is not None and reading.value > 0.1

    @pytest.mark.parametrize("shapes", [[FRONT, None], [FRONT, FRONT[:3]], [FRONT]])
    def test_no_face_no_landmarks_or_one_photo_is_not_measured(self, shapes):
        """@tc TC-API03-021-P03"""
        assert measure(shapes) is None

    def test_the_motion_is_small_when_the_face_does_not_move(self):
        """@tc TC-API03-021-P04"""
        reading = measure([FRONT, FRONT])
        assert reading is not None and reading.motion == 0.0 and reading.value < 1e-9


def coloured(rgb_gain, noise_seed=0, size=200):
    rng = numpy.random.default_rng(noise_seed)
    base = 128.0 + rng.normal(0, 3, (size, size, 1))
    pixels = base * numpy.array([rgb_gain[2], rgb_gain[1], rgb_gain[0]])  # stored as B, G, R
    return DecodedImage(size, size, numpy.clip(pixels, 0, 255).astype(numpy.float32))


TINT = {"red": (1.2, 0.95, 0.95), "green": (0.95, 1.2, 0.95), "blue": (0.95, 0.95, 1.2), "yellow": (1.12, 1.12, 0.9), "white": (1.0, 1.0, 1.0)}


class TestFlashResponse:
    def test_a_face_that_takes_on_each_colour_scores_clearly_above_zero(self):
        """@tc TC-API03-021-P05"""
        sequence = ("red", "green", "blue", "yellow")
        signals = OpenCvBurstSignalsService().burst_signals([coloured(TINT[c], i) for i, c in enumerate(sequence)], flash=sequence)
        assert signals.flash_measured and signals.flash_response > 0.02

    def test_a_picture_that_does_not_change_scores_about_zero(self):
        """@tc TC-API03-021-P06"""
        sequence = ("red", "green", "blue", "yellow")
        signals = OpenCvBurstSignalsService().burst_signals([coloured(TINT["white"], i) for i, _ in enumerate(sequence)], flash=sequence)
        assert signals.flash_measured and abs(signals.flash_response) < 0.004

    def test_a_picture_that_shows_the_wrong_colours_scores_below_zero(self):
        """@tc TC-API03-021-P07"""
        shown, asked = ("blue", "red", "yellow", "green"), ("red", "green", "blue", "yellow")
        signals = OpenCvBurstSignalsService().burst_signals([coloured(TINT[c], i) for i, c in enumerate(shown)], flash=asked)
        assert signals.flash_response < 0.004

    @pytest.mark.parametrize("flash", [None, ("red", "green"), ("red", "pink", "blue", "green")])
    def test_it_is_not_measured_without_one_photo_per_known_colour(self, flash):
        """@tc TC-API03-021-P08"""
        images = [coloured(TINT["red"], i) for i in range(4)]
        assert not OpenCvBurstSignalsService().burst_signals(images, flash=flash).flash_measured

    def test_a_grey_picture_has_no_colours_to_read(self):
        """@tc TC-API03-021-P09"""
        grey = [DecodedImage(200, 200, numpy.full((200, 200), 128.0, dtype=numpy.float32)) for _ in range(2)]
        assert not OpenCvBurstSignalsService().burst_signals(grey, flash=("red", "green")).flash_measured
