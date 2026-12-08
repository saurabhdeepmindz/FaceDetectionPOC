"""
@file     libs/observability/services/tracing_service.py
@module   Audit and logging
@description
  Request id helper: make a new id, or keep a caller's id only when it is safe.
  In plain words: one id follows a request through the logs; a hostile id from outside is never kept.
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
import re
import uuid

SAFE_REQUEST_ID = re.compile(r"[A-Za-z0-9._-]{8,64}")


class TracingService:
    """
    @class TracingService
    @story US-SEC01-019, US-SEC01-026
    @subtask ST-SEC01-019-BE-01
    In plain words: makes request ids and keeps a caller's id only when it is plain and of a fair size.
    @dependencies none
    Class RTM: US-SEC01-019, US-SEC01-026 | ST-SEC01-019-BE-01 | no contract
    """

    def new_request_id(self) -> str:
        """
        @method TracingService.new_request_id
        @story US-SEC01-019, US-SEC01-026
        A new random id (32 hex characters).
        """
        return uuid.uuid4().hex

    def accept_request_id(self, header: str | None) -> str:
        """
        @method TracingService.accept_request_id
        @story US-SEC01-019, US-SEC01-026
        Keep the caller's id when it is 8 to 64 plain characters (letters, digits, dot, dash, underscore); else new.
        """
        if header is not None and SAFE_REQUEST_ID.fullmatch(header):
            return header
        return self.new_request_id()
