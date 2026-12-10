"""
@file     libs/pipeline/services/call_record_service.py
@module   Device API: enrolment
@description
  Builds and writes the one log row of a call, with the old and new template versions when a face was replaced.
  In plain words: no image, template or name goes in; a write failure is raised.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/call_record_service.py
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-03
@contract C-API01-01
@owasp   A09 AC-SEC-API-01-10, AC-SEC-API-01-17
"""

from collections.abc import Mapping
from datetime import UTC, datetime
from typing import Any

from libs.common import TenantScope
from libs.pipeline.ports.check_log_port import CallRow, CheckLogPort, UsageCounterPort

ROW_FIELDS = frozenset(CallRow.__dataclass_fields__)

COUNTED_CALLS = frozenset({"verify", "identify"})
COUNTED_OUTCOMES = frozenset({"matched", "not_matched"})


class CallRecordService:
    """
    @class CallRecordService
    @story US-API01-010
    @subtask ST-API01-010-BE-03
    @contract C-API01-01
    @owasp A09 AC-SEC-API-01-10, AC-SEC-API-01-17
    In plain words: `record(...)` writes one `CallRow` through the port. Only named fields are copied, so an image, a template or a
    name that is passed by mistake is left behind.
    @dependencies CheckLogPort, UsageCounterPort
    Class RTM: US-API01-010 | ST-API01-010-BE-03 | C-API01-01 | A09 AC-SEC-API-01-10, AC-SEC-API-01-17
    """

    def __init__(self, log: CheckLogPort, usage: UsageCounterPort | None = None, unit_of_work: Any = None, observer: Any = None) -> None:
        self._log, self._usage, self._uow, self._observer = log, usage, unit_of_work, observer

    async def record(self, tenant_id: str, key_prefix: str, group_id: str, outcome: str, request_id: str, timings_ms: Mapping[str, float],
                     reason_code: str | None = None, old_version: int | None = None, new_version: int | None = None, **details: Any) -> CallRow:
        """
        @method CallRecordService.record
        @story US-API01-010
        Builds the row (step 1 and 2), adds the replacement versions (3), writes it (4) and calls the usage port with count off (5).
        """
        row = self._build_row(tenant_id, key_prefix, group_id, outcome, request_id, timings_ms, reason_code, details)
        extra = self.replacement_details(old_version, new_version)
        row = CallRow(**{**row.__dict__, **extra})
        await self._commit_together(row, tenant_id, key_prefix)
        if self._observer is not None:
            try:
                self._observer(str(details.get("call", "check")), outcome, timings_ms, reason_code)  # figures for the metrics route; a failure here never fails the call
            except Exception:  # noqa: BLE001  # nosec B110
                pass
        return row

    async def _commit_together(self, row: CallRow, tenant_id: str, key_prefix: str) -> None:
        """The log row and the usage count are written as two steps of one unit of work (Annex C C.6), so both stay or both are undone."""

        async def write_row(session: Any) -> None:
            await self._joined(self._log, session).write(row)

        counted, photos = self.is_counted(row)
        kind = self.usage_kind(row)

        async def count_call(session: Any) -> None:
            if self._usage is not None:
                await self._joined(self._usage, session).count(tenant_id, counted, photos, kind)

        if self._uow is None:
            await write_row(None)
            await count_call(None)
            return
        await self._uow.run(TenantScope.for_tenant(tenant_id, key_prefix), [write_row, count_call])

    @staticmethod
    def is_counted(row: CallRow) -> tuple[bool, int]:
        """CD-17: a verify or identify that ran the comparison (matched or not matched) counts one check and its photos; enrolment, a refused or a failed call counts nothing."""
        counted = getattr(row, "call", None) in COUNTED_CALLS and row.outcome in COUNTED_OUTCOMES
        return counted, int(getattr(row, "photos_count", 0) or 0) if counted else 0

    @staticmethod
    def usage_kind(row: CallRow) -> str | None:
        """What a verify or identify ended in, for the platform usage report: matched, not_matched, spoof (a refusal whose reason names a spoof) or refused; anything else is not shown."""
        if getattr(row, "call", None) not in COUNTED_CALLS:
            return None
        if row.outcome in COUNTED_OUTCOMES:
            return str(row.outcome)
        if row.outcome == "refused":
            return "spoof" if "SPOOF" in str(getattr(row, "reason_code", "") or "").upper() else "refused"
        return None

    @staticmethod
    def _joined(port: Any, session: Any) -> Any:
        """A database port joins the transaction of the unit of work; a fake without `with_session` is used as it is."""
        join = getattr(port, "with_session", None)
        return port if join is None or session is None else join(session)

    @staticmethod
    def replacement_details(old_version: int | None, new_version: int | None) -> dict:
        """
        @method CallRecordService.replacement_details
        @story US-API01-010
        The old and new template version numbers when a face was replaced; nothing of the template itself.
        """
        if old_version is None or new_version is None:
            return {}
        return {"old_template_version": int(old_version), "new_template_version": int(new_version)}

    @staticmethod
    def _build_row(tenant_id: str, key_prefix: str, group_id: str, outcome: str, request_id: str, timings_ms: Mapping[str, float],
                   reason_code: str | None, details: Mapping[str, Any]) -> CallRow:
        """
        @method CallRecordService._build_row
        @story US-API01-010
        One row: time, tenant, key prefix, group, outcome, reason code, request id, timings and the DR-12 columns. Only fields
        of `CallRow` are taken from `details`.
        """
        picked = {k: v for k, v in details.items() if k in ROW_FIELDS - {"old_template_version", "new_template_version"}}
        picked.setdefault("call", "enroll")
        return CallRow(occurred_at=datetime.now(UTC).isoformat(), tenant_id=tenant_id, key_prefix=key_prefix, group_id=group_id,
                       outcome=outcome, reason_code=reason_code, request_id=request_id, timings_ms=dict(timings_ms), **picked)
