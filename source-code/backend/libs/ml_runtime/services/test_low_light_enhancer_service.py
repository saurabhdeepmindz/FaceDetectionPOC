"""
@file     libs/ml_runtime/services/test_low_light_enhancer_service.py
@module   Device API: live-person check
@description
  Tests of the low-light lift and of its use in the face-crop live-person service.
  In plain words: a dim picture gets brighter, its colours stay, a bright one is left alone, and the score says when the lift was used.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R104)
@lld-synced v0.2
@status   built
@story    US-API03-017
@subtask  ST-API03-017-BE-02
"""
import numpy

from libs.ml_runtime import DecodedImage, DetectedFace, FaceCropLivePersonService, LowLightEnhancerService


def picture(level: int, size: int = 160) -> numpy.ndarray:
    rng = numpy.random.default_rng(3)
    base = numpy.full((size, size, 3), level, dtype=numpy.int16) + rng.integers(-12, 13, (size, size, 3), dtype=numpy.int16)
    return numpy.clip(base, 0, 255).astype(numpy.uint8)


class Sessions:
    """Two stand-in model sessions whose answer does not depend on the picture."""

    def __init__(self, seen: list):
        self.seen = seen

    def run(self, _outputs, feed):
        self.seen.append(next(iter(feed.values())).mean())
        return [numpy.array([[0.1, 0.8, 0.1]], dtype=numpy.float32)]

    def get_inputs(self):
        class Input:
            name = "input"
        return [Input()]


class OneFace:
    def detect(self, image):
        return [DetectedFace(30, 30, 100, 100, 0.95)]


class TestLowLightEnhancerService:
    def test_a_dim_picture_gets_brighter(self):
        """@tc TC-API03-017-P01"""
        dim = picture(40)
        lifted = LowLightEnhancerService().brighten(dim, 40.0)
        assert lifted.shape == dim.shape and lifted.dtype == numpy.uint8 and lifted.mean() > dim.mean() + 15

    def test_the_stronger_lift_is_used_for_a_darker_face(self):
        """@tc TC-API03-017-P02"""
        dim = picture(50)
        assert LowLightEnhancerService().brighten(dim, 40.0).mean() > LowLightEnhancerService().brighten(dim, 70.0).mean()

    def test_the_colours_are_kept(self):
        """@tc TC-API03-017-P03"""
        tinted = picture(60)
        tinted[..., 2] = numpy.clip(tinted[..., 2].astype(numpy.int16) + 50, 0, 255).astype(numpy.uint8)  # a red cast, as a screen or a print can give
        lifted = LowLightEnhancerService().brighten(tinted, 60.0)
        assert lifted[..., 2].mean() - lifted[..., 0].mean() > 20  # the red channel still stands out from the blue one

    def test_the_input_is_not_changed(self):
        """@tc TC-API03-017-P04"""
        dim = picture(40)
        before = dim.copy()
        LowLightEnhancerService().brighten(dim, 40.0)
        assert numpy.array_equal(dim, before)

    def test_face_brightness_is_the_mean_grey_of_the_box_and_a_bad_box_is_never_dim(self):
        """@tc TC-API03-017-P05"""
        pic = picture(100)
        pic[20:60, 20:60] = 200
        service = LowLightEnhancerService()
        assert abs(service.face_brightness(pic, (20, 20, 40, 40)) - 200) < 1
        assert service.face_brightness(pic, (500, 500, 10, 10)) == 255.0 and service.face_brightness(pic, (0, 0, 0, 0)) == 255.0


class TestFaceCropUsesTheLift:
    def make(self, level: int, **extra):
        seen: list = []
        service = FaceCropLivePersonService(OneFace(), sessions=(Sessions(seen), Sessions(seen)), **extra)
        return service, DecodedImage(160, 160, picture(level)), seen

    def test_a_dim_face_is_brightened_before_scoring_and_flagged(self):
        """@tc TC-API03-017-P06"""
        service, image, seen = self.make(35, low_light=LowLightEnhancerService(), dim_below=78.0)
        assert service.score(image).low_light is True
        service2, image2, seen2 = self.make(35)
        assert service2.score(image2).low_light is False and min(seen) > max(seen2)

    def test_a_bright_face_is_left_alone(self):
        """@tc TC-API03-017-P07"""
        service, image, _ = self.make(140, low_light=LowLightEnhancerService(), dim_below=78.0)
        assert service.score(image).low_light is False

    def test_a_missing_opencv_scores_the_original_picture(self):
        """@tc TC-API03-017-P08"""
        class NoCv:
            def face_brightness(self, pixels, box):
                return 10.0

            def brighten(self, pixels, level):
                raise ImportError("no cv2")

        service, image, _ = self.make(35, low_light=NoCv(), dim_below=78.0)
        assert service.score(image).low_light is False
