"""
@file     libs/observability/services/test_log_masking_service.py
@module   Session and credentials
@description
  Unit tests of LogMaskingService, run through the real `logging` module.
  In plain words: what goes into a log line comes out masked, on one line.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/test_log_masking_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017, US-SEC01-006
@subtask  ST-SEC01-017-BE-02
"""
import base64
import io
import logging

import pytest

from libs.observability.services.log_masking_service import LogMaskingService

HEX64 = "ab12" * 16
KEY = "kid_test_001.syntheticSecretValue0123456789abc"
IMAGE = base64.b64encode(bytes(range(256)) * 2).decode()
VECTOR = [round(i / 7, 4) for i in range(1, 513)]


def _emit(msg, *args, **extra):
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(message)s | %(extra_view)s"))
    handler.addFilter(LogMaskingService())
    log = logging.getLogger(f"mask-test-{id(stream)}")
    log.propagate = False
    log.setLevel(logging.DEBUG)
    log.addHandler(handler)
    log.info(msg, *args, extra={"extra_view": "", **extra})
    return stream.getvalue()


class TestLogMaskingService:
    """
    @class TestLogMaskingService
    @story US-SEC01-017, US-SEC01-006
    @subtask ST-SEC01-017-BE-02
    In plain words: the tests of this piece.
    """

    @pytest.mark.security
    def test_tc_sec01_017_s02(self):
        """
        @tc TC-SEC01-017-S02
        @story US-SEC01-017, US-SEC01-006
        @ac AC-SEC01-017-02
        In plain words: a key, a token, a hash, an image and a face vector sent to the log never appear in the output.
        """
        out = _emit("call key=%s auth Bearer abcdefghijklmnopqrstuvwxyz0123 hash %s img %s vec %s",  # test-only- synthetic value
                    KEY, HEX64, IMAGE, VECTOR)
        for secret in (KEY.split(".")[1], "abcdefghijklmnopqrstuvwxyz0123", HEX64, IMAGE[:60], "0.1429"):
            assert secret not in out

    def test_sensitive_field_in_mapping_args_is_masked(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a password or token inside a logged dict is masked, other fields stay.
        """
        out = _emit("body %s", {"user": "u1", "password": "pw-value-1", "nested": {"refresh_token": "tok-123"}})
        assert "pw-value-1" not in out and "tok-123" not in out and "u1" in out

    def test_extra_fields_masked_by_name(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a field passed as `extra` with a sensitive name is masked; image and bytes are never logged.
        """
        out = _emit("hello", access_token="tok-value-777", face_template=b"\x01\x02rawbytes", tenant_id="t-9")  # test-only- synthetic value
        assert "tok-value-777" not in out and "rawbytes" not in out

    def test_line_breaks_removed(self):
        """
        @tc -
        @story US-SEC01-006
        In plain words: a value cannot start a fake second log line.
        """
        out = _emit("name=%s", "bob\r\nINFO forged entry")
        assert "\n" not in out.rstrip("\n") and "\r" not in out

    def test_plain_text_is_unchanged(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: ordinary messages pass through as they are, and the record is still logged.
        """
        record = logging.LogRecord("n", logging.INFO, "f", 1, "request %s done in %d ms", ("r-1", 12), None)
        assert LogMaskingService().filter(record) is True
        assert record.getMessage() == "request r-1 done in 12 ms"

    def test_failure_inside_filter_never_leaks(self):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a message that cannot be built is replaced, not logged raw.
        """
        record = logging.LogRecord("n", logging.INFO, "f", 1, "bad %d", ("secret-text",), None)
        LogMaskingService().filter(record)
        assert "secret-text" not in record.getMessage()
