"""
@file     libs/observability/services/security_log_service.py
@module   Audit and logging
@description
  Writes refusals and sign-in results as JSON lines through the log sink.
  In plain words: one safe line per security event; only listed fields, no secret, no line break.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/security_log_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-019, US-SEC01-001
@subtask  ST-SEC01-019-BE-02
"""
import json
from collections.abc import Callable, Mapping
from datetime import UTC, datetime
from typing import Any

from libs.observability.ports.log_sink_port import LogSinkPort

CONTEXT_FIELDS = ("request_id", "method", "route", "status", "tenant_id")
SIGN_IN_FIELDS = ("outcome", "role_scope", "request_id")
MAX_VALUE_LENGTH = 200


def _plain(value: Any) -> Any:
    """Keep numbers; turn text into one cut line without control characters."""
    if isinstance(value, bool | int | float) or value is None:
        return value
    text = "".join(ch if ch.isprintable() else " " for ch in str(value))
    return text[:MAX_VALUE_LENGTH]


def _read(source: Any, name: str) -> Any:
    if isinstance(source, Mapping):
        return source.get(name)
    return getattr(source, name, None)


class SecurityLogService:
    """
    @class SecurityLogService
    @story US-SEC01-019, US-SEC01-001
    @subtask ST-SEC01-019-BE-02
    In plain words: turns a refusal or a sign-in result into one safe JSON line for the log store.
    @dependencies LogSinkPort
    Class RTM: US-SEC01-019, US-SEC01-001 | ST-SEC01-019-BE-02 | no contract
    """

    def __init__(self, sink: LogSinkPort, clock: Callable[[], datetime] | None = None) -> None:
        self._sink = sink
        self._clock = clock or (lambda: datetime.now(UTC))

    def refusal(self, request_ctx: Any, reason: str) -> None:
        """
        @method SecurityLogService.refusal
        @story US-SEC01-019, US-SEC01-001
        Write one line for a refused request: listed context fields and the reason code only.
        """
        record = self._pick(request_ctx, CONTEXT_FIELDS)
        record["reason"] = _plain(reason)
        self._emit("refusal", record)

    def sign_in(self, result: Any) -> None:
        """
        @method SecurityLogService.sign_in
        @story US-SEC01-019, US-SEC01-001
        Write one line for a sign-in result: outcome and role scope only (no user name, no password).
        """
        self._emit("sign_in", self._pick(result, SIGN_IN_FIELDS))

    def _pick(self, source: Any, names: tuple[str, ...]) -> dict[str, Any]:
        record: dict[str, Any] = {}
        for name in names:
            value = _read(source, name)
            if value is not None:
                record[name] = _plain(value)
        return record

    def _emit(self, event: str, fields: dict[str, Any]) -> None:
        record = {"time": self._clock().astimezone(UTC).isoformat(), "event": event, **fields}
        self._sink.write(json.dumps(record, separators=(",", ":"), ensure_ascii=True))
