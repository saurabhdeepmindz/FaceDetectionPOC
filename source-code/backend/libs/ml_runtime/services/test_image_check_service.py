"""
@file     libs/ml_runtime/services/test_image_check_service.py
@module   Input handling
@description
  Unit tests of the image check service.
  In plain words: type by content, size, name, pixel cap and structure are each refused with the right error; nothing is written to disk.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/services/test_image_check_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-02
@owasp   A03 AC-SEC-PLT-15
"""
import builtins
import os
import tempfile
from pathlib import Path

import pytest

from config.security_settings import SecuritySettings
from libs.common import PayloadTooLargeException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.models.checked_image_model import CheckedImage
from libs.ml_runtime.services.image_check_service import ImageCheckService
from tests.data.images.make_upload_test_set import (
    INVALID,
    OK,
    TOO_LARGE,
    UploadTestSetBuilder,
    jpeg,
    png,
    webp,
)

CASES = UploadTestSetBuilder().cases()
EXPECTED = {OK: None, INVALID: InvalidImageException, TOO_LARGE: PayloadTooLargeException}


def _service(**kw) -> ImageCheckService:
    return ImageCheckService(SecuritySettings(environment="test", **kw))


class TestImageCheckService:
    """
    @class TestImageCheckService
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-02
    @owasp A03 AC-SEC-PLT-15
    In plain words: the unit tests of this piece (the security case TC-SEC01-008-S01 is in tests/security/test_image_upload.py).
    """

    @pytest.mark.parametrize("case", CASES, ids=[c.name for c in CASES])
    def test_every_case_of_the_upload_set_has_its_outcome(self, case):
        """
        @tc -
        @story US-SEC01-008
        """
        error = EXPECTED[case.outcome]
        if error is None:
            assert isinstance(_service().check(case.data, case.declared_name), CheckedImage)
        else:
            with pytest.raises(error):
                _service().check(case.data, case.declared_name)

    def test_the_result_tells_kind_and_size_from_the_bytes(self):
        """
        @tc -
        @story US-SEC01-008
        """
        for data, kind in ((png(30, 20), "png"), (jpeg(30, 20), "jpeg"), (webp(30, 20), "webp")):
            checked = _service().check(data, "x.bin")
            assert (checked.kind, checked.width, checked.height, checked.size_bytes) == (kind, 30, 20, len(data))

    def test_the_name_does_not_decide_the_type(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert _service().check(png(), "photo.jpg").kind == "png"
        with pytest.raises(InvalidImageException):
            _service().check(b"MZ" + b"\x00" * 100, "photo.png")

    def test_the_limits_are_settings(self):
        """
        @tc -
        @story US-SEC01-008
        """
        small = _service(max_image_megabytes=1, max_image_pixels=16)
        with pytest.raises(PayloadTooLargeException):
            small.check(png(17, 8), "a.png")
        assert small.check(png(16, 16), "a.png").width == 16
        with pytest.raises(PayloadTooLargeException):
            small.check(png() + b"\x00" * (1024 * 1024), "a.png")

    @pytest.mark.parametrize("data", [None, "text", 5, [], {}, b""])
    def test_a_value_that_is_not_bytes_is_refused(self, data):
        """
        @tc -
        @story US-SEC01-008
        """
        with pytest.raises(InvalidImageException):
            _service().check(data, "a.png")

    @pytest.mark.parametrize("name", [None, 5, b"a.png", ["a.png"]])
    def test_a_name_that_is_not_text_is_refused(self, name):
        """
        @tc -
        @story US-SEC01-008
        """
        with pytest.raises(InvalidImageException):
            _service().check(png(), name)

    def test_a_byte_array_is_accepted_like_bytes(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert _service().check(bytearray(png()), "a.png").kind == "png"

    def test_the_printed_result_does_not_show_the_image(self):
        """
        @tc -
        @story US-SEC01-008
        In plain words: a log line that prints the result carries no picture.
        """
        checked = _service().check(png(), "a.png")
        assert "data" not in repr(checked) and "\\x89PNG" not in repr(checked)

    def test_a_check_writes_nothing_to_disk(self, monkeypatch):
        """
        @tc -
        @story US-SEC01-008
        """
        def refuse(*args, **kwargs):
            raise AssertionError("the check touched the disk")

        for owner, name in ((builtins, "open"), (os, "open"), (os, "mkdir"), (tempfile, "NamedTemporaryFile"),
                            (tempfile, "mkstemp"), (tempfile, "TemporaryFile"), (Path, "write_bytes"), (Path, "open")):
            monkeypatch.setattr(owner, name, refuse)
        assert _service().check(png(), "a.png").kind == "png"
        with pytest.raises(InvalidImageException):
            _service().check(png()[:-20], "a.png")
