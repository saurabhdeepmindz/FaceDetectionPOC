"""
@file     libs/ml_runtime/errors/test_invalid_image_exception.py
@module   Input handling
@description
  Test of the invalid-image refusal.
  In plain words: Test of the invalid-image refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-008, US-SEC01-011
@subtask  ST-SEC01-008-BE-03
"""
from libs.common import BaseApiException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException


class TestInvalidImageException:
    """
    @class TestInvalidImageException
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-03
    In plain words: supporting tests, no TC id.
    """

    def test_fixed_code_status_message(self):
        """
        @tc -
        @story US-SEC01-008
        """
        exc = InvalidImageException()
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("INVALID_IMAGE", 400)
        assert str(exc) == "INVALID_IMAGE"
