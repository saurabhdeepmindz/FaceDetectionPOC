"""
@file     libs/access/services/refusal_recorder_service.py
@module   Access control
@description
  Writes one refusal to the security log, the audit log and the refusal counter; each channel is best effort.
  In plain words: a refused request leaves a trace in three places, and a broken one never hides the refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-05
"""

import contextlib
import uuid
from collections.abc import Mapping
from typing import Any

from libs.audit import AuditAction, AuditWriterPort
from libs.observability import MetricsService, SecurityLogService


class RefusalRecorderService:
    """
    @class RefusalRecorderService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-05
    @owasp A09 AC-SEC-PLT-47
    In plain words: helper of AccessGuardService; log line, audit entry and counter for one refusal.
    @dependencies AuditService.record, MetricsService.count_refusal, SecurityLogService.refusal
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-05 | no contract | A09 AC-SEC-PLT-47
    """

    def __init__(self, log: SecurityLogService, audit: AuditWriterPort, metrics: MetricsService) -> None:
        self._log, self._audit, self._metrics = log, audit, metrics

    async def record(self, reason: str, request_ctx: Any) -> None:
        """
        @method RefusalRecorderService.record
        @story US-SEC01-001
        Only the reason code and the route go in; no key, token or body. A failing channel does not stop the others.
        """
        route = _read(request_ctx, "route") or "unknown"
        with contextlib.suppress(Exception):
            self._log.refusal(request_ctx if request_ctx is not None else {}, reason)
        with contextlib.suppress(Exception):
            self._metrics.count_refusal(route)
        with contextlib.suppress(Exception):
            await self._audit.record(
                actor=None, action=AuditAction.REFUSAL, target=str(route)[:200], result="refused",
                tenant_id=_tenant(_read(request_ctx, "tenant_id")), details={"reason": str(reason)[:100]})


def _read(source: Any, name: str) -> Any:
    if isinstance(source, Mapping):
        return source.get(name)
    return getattr(source, name, None)


def _tenant(value: Any) -> uuid.UUID | None:
    try:
        return uuid.UUID(str(value)) if value else None
    except ValueError:
        return None
