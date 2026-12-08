"""
@file     libs/common/errors/test_payload_too_large_exception.py
@module   Input handling
@description
  Test of the payload-too-large refusal.
  In plain words: Test of the payload-too-large refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-008, US-SEC01-011
@subtask  ST-SEC01-008-BE-03
"""
from libs.common.errors.base_exception import BaseApiException
from libs.common.errors.payload_too_large_exception import PayloadTooLargeException


class TestPayloadTooLargeException:
    """
    @class TestPayloadTooLargeException
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-03
    In plain words: supporting tests, no TC id.
    """

    def test_fixed_code_status_message(self):
        """
        @tc -
        @story US-SEC01-008
        """
        exc = PayloadTooLargeException()
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("PAYLOAD_TOO_LARGE", 413)
        assert exc.message == "The request is too large."
        assert str(exc) == "PAYLOAD_TOO_LARGE"
