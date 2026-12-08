"""
@file     libs/observability/services/test_security_log_service.py
@module   Audit and logging
@description
  Tests of the security log lines.
  In plain words: a refusal or a sign-in result becomes one JSON line with only safe fields.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/test_security_log_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-001
@subtask  ST-SEC01-019-BE-02
"""
import json
from datetime import UTC, datetime

from libs.observability.ports.log_sink_port import LogSinkPort
from libs.observability.ports.stdout_log_sink_port import StdoutLogSink
from libs.observability.services.security_log_service import SecurityLogService

FIXED = datetime(2026, 12, 6, 10, 0, tzinfo=UTC)


class ListSink(LogSinkPort):
    def __init__(self) -> None:
        self.lines: list[str] = []

    def write(self, line: str) -> None:
        self.lines.append(line)


def _service() -> tuple[SecurityLogService, ListSink]:
    sink = ListSink()
    return SecurityLogService(sink, clock=lambda: FIXED), sink


class TestSecurityLogService:
    """
    @class TestSecurityLogService
    @story US-SEC01-019, US-SEC01-001
    @subtask ST-SEC01-019-BE-02
    In plain words: the tests of this piece.
    """

    def test_refusal_writes_one_json_line_with_request_id(self):
        """
        @story US-SEC01-019
        In plain words: a refusal is one line with the request id, route, method and reason.
        """
        service, sink = _service()
        ctx = {"request_id": "req-0001-abcd", "method": "POST", "route": "/v1/verify", "status": 403}
        service.refusal(ctx, "KEY_REVOKED")
        assert len(sink.lines) == 1
        record = json.loads(sink.lines[0])
        assert record["event"] == "refusal"
        assert record["request_id"] == "req-0001-abcd"
        assert record["reason"] == "KEY_REVOKED"
        assert record["route"] == "/v1/verify"
        assert record["time"] == "2026-12-06T10:00:00+00:00"

    def test_sign_in_writes_outcome_and_role_scope_only(self):
        """
        @story US-SEC01-019
        In plain words: a sign-in line holds the outcome and role scope, never the user name or password.
        """
        service, sink = _service()
        service.sign_in({"outcome": "failure", "role_scope": "tenant", "request_id": "req-0002-abcd",
                         "username": "jane@example.com", "password": "synthetic-pass"})
        record = json.loads(sink.lines[0])
        assert record["event"] == "sign_in" and record["outcome"] == "failure"
        assert record["role_scope"] == "tenant"
        assert "jane" not in sink.lines[0] and "synthetic-pass" not in sink.lines[0]

    def test_unlisted_fields_and_secret_shapes_are_left_out(self):
        """
        @story US-SEC01-019
        In plain words: a header value, key or token placed in the context never reaches the line.
        """
        service, sink = _service()
        ctx = {"request_id": "req-0003-abcd", "route": "/v1/x", "authorization": "Bearer abc.def.ghi",
               "api_key": "fd_live_synthetic", "body": "data:image/png;base64,AAAA"}
        service.refusal(ctx, "NO_KEY")
        line = sink.lines[0]
        for leaked in ("Bearer", "fd_live_synthetic", "base64", "authorization", "api_key"):
            assert leaked not in line

    def test_line_breaks_in_values_cannot_forge_a_second_line(self):
        """
        @story US-SEC01-019
        In plain words: a route or reason with a line break stays on one line.
        """
        service, sink = _service()
        service.refusal({"request_id": "req-0004-abcd", "route": "/a\n{\"event\":\"fake\"}"}, "X\r\nY")
        assert len(sink.lines) == 1
        assert "\n" not in sink.lines[0] and "\r" not in sink.lines[0]
        assert json.loads(sink.lines[0])["event"] == "refusal"

    def test_object_context_is_read_too(self):
        """
        @story US-SEC01-019
        In plain words: a context object with attributes works the same as a mapping.
        """
        class Ctx:
            request_id = "req-0005-abcd"
            route = "/v1/y"
            method = "GET"

        service, sink = _service()
        service.refusal(Ctx(), "RATE_LIMITED")
        assert json.loads(sink.lines[0])["route"] == "/v1/y"

    def test_stdout_sink_prints_the_line(self, capsys):
        """
        @story US-SEC01-019
        In plain words: the stand-in log store writes each line to standard output.
        """
        StdoutLogSink().write('{"event":"x"}')
        assert capsys.readouterr().out == '{"event":"x"}\n'
