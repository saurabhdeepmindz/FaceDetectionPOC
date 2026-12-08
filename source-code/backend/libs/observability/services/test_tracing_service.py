"""
@file     libs/observability/services/test_tracing_service.py
@module   Audit and logging
@description
  Tests of the request id helper.
  In plain words: a request id from outside is kept only when it is safe, else a new one is made.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/tracing_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-026
@subtask  ST-SEC01-019-BE-01
"""
import pytest

from libs.observability.services.tracing_service import TracingService


class TestTracingService:
    """
    @class TestTracingService
    @story US-SEC01-019, US-SEC01-026
    @subtask ST-SEC01-019-BE-01
    In plain words: the tests of the request id helper.
    """

    def test_new_request_id_is_unique_and_safe(self):
        """
        @story US-SEC01-026
        In plain words: each new id is different and made of plain characters.
        """
        service = TracingService()
        first, second = service.new_request_id(), service.new_request_id()
        assert first != second
        assert first.isalnum() and len(first) == 32

    def test_accept_request_id_keeps_a_safe_value(self):
        """
        @story US-SEC01-026
        In plain words: a well-formed id from the caller is kept so one id follows the request.
        """
        assert TracingService().accept_request_id("req-1234_ABCD.9") == "req-1234_ABCD.9"

    @pytest.mark.parametrize("header", [None, "", "short", "a" * 65, "bad id with spaces", "x\r\nSet-Cookie: a=b", "<script>alert(1)</script>"])
    def test_accept_request_id_replaces_an_unsafe_value(self, header):
        """
        @story US-SEC01-026
        In plain words: an empty, odd or hostile id is thrown away and a new one is made.
        """
        service = TracingService()
        result = service.accept_request_id(header)
        assert result != header
        assert result.isalnum() and len(result) == 32
