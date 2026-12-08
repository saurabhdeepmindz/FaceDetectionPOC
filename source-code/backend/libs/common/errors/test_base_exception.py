"""
@file     libs/common/errors/test_base_exception.py
@module   Error handling
@description
  Tests of the base exception and the service-unavailable exception.
  In plain words: checks the fixed code, status and message, and that the text of the exception never
  carries anything from inside the server.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/test_base_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-02
"""
from libs.common.errors.base_exception import BaseApiException
from libs.common.errors.service_unavailable_exception import ServiceUnavailableException


class TestBaseException:
    """
    @class TestBaseException
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_base_defaults(self):
        """
        @tc -
        @story US-SEC01-026
        @ac AC-SEC01-026-01
        In plain words: the base carries a code, a status, a fixed message and an optional hint.
        """
        exc = BaseApiException("Try a smaller file.")
        assert (exc.code, exc.http_status, exc.hint) == ("INTERNAL_ERROR", 500, "Try a smaller file.")
        assert BaseApiException().hint is None and isinstance(exc, Exception)

    def test_service_unavailable_is_503(self):
        """
        @tc -
        @story US-SEC01-026
        @ac AC-SEC01-026-01
        In plain words: SERVICE_UNAVAILABLE answers 503 and is a kind of base exception.
        """
        exc = ServiceUnavailableException()
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("SERVICE_UNAVAILABLE", 503)
        assert exc.message

    def test_text_never_carries_inner_detail(self):
        """
        @tc -
        @story US-SEC01-026
        @ac AC-SEC01-026-01
        In plain words: the exception text is the code only, so no inner message, path or query can leak.
        """
        try:
            try:
                raise RuntimeError("connection to db.internal:5432 failed: SELECT * FROM t")
            except RuntimeError as inner:
                raise ServiceUnavailableException() from inner
        except ServiceUnavailableException as exc:
            assert str(exc) == "SERVICE_UNAVAILABLE"
            assert exc.args == ("SERVICE_UNAVAILABLE",)
