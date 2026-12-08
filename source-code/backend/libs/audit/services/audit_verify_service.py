"""
@file     libs/audit/services/audit_verify_service.py
@module   Audit and logging
@description
  Tamper check of the audit log (DR-18): recomputes every row MAC and compares each sealed day.
  In plain words: finds the first changed, removed, added or replaced entry, or reports none.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_verify_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-05
"""
import uuid
from datetime import UTC, date, datetime, timedelta

from libs.audit.ports.audit_seal_store_port import AuditSealStorePort
from libs.audit.repositories.audit_log.contract import AuditLogRepository
from libs.audit.services.audit_chain_service import AuditChainService


class AuditVerifyService:
    """
    @class AuditVerifyService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    @owasp A08 AC-SEC-PLT-45
    In plain words: returns the first broken entry, or none.
    @dependencies AuditLogRepository.range, AuditChainService, AuditSealStorePort
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-05 | no contract | A08 AC-SEC-PLT-45
    """

    def __init__(self, repo: AuditLogRepository, chain: AuditChainService, seals: AuditSealStorePort) -> None:
        self._repo, self._chain, self._seals = repo, chain, seals

    async def verify_chain(self, tenant_id: uuid.UUID | None, start: datetime, end: datetime) -> dict | None:
        """
        @method AuditVerifyService.verify_chain
        @story US-SEC01-018
        Returns {"entry_id", "reason"} for the first broken entry, or None. Reasons: mac_mismatch, missing,
        added, replaced. The name is kept from the LLD; under DR-18 it checks row MACs and daily seals.
        """
        self._need_zone(start, end)
        rows = await self._repo.range(tenant_id, start, end)
        for row in rows:
            if not self._chain.matches(row):
                return {"entry_id": row.id, "reason": "mac_mismatch"}
        for day in self._whole_days(start, end):
            found = await self._check_day(tenant_id, day, rows)
            if found:
                return found
        return None

    async def seal_day(self, tenant_id: uuid.UUID | None, day: date) -> str:
        """
        Seals one finished UTC day: refuses when any entry already fails its MAC; a day is sealed once.
        Returns the digest.
        """
        begin = datetime(day.year, day.month, day.day, tzinfo=UTC)
        rows = await self._repo.range(tenant_id, begin, begin + timedelta(days=1))
        if any(not self._chain.matches(row) for row in rows):
            raise ValueError("an entry fails its MAC; the day is not sealed")
        digest = self._chain.seal(day, rows)
        await self._seals.put(tenant_id, day, digest, [[r.id, r.row_mac] for r in rows])
        return digest

    async def _check_day(self, tenant_id: uuid.UUID | None, day: date, rows: list) -> dict | None:
        stored = await self._seals.get(tenant_id, day)
        if stored is None:
            return None
        today = [r for r in rows if r.created_at.astimezone(UTC).date() == day]
        known = {r.id: r.row_mac for r in today}
        for entry_id, mac in sorted((int(i), m) for i, m in stored["rows"]):
            if entry_id not in known:
                return {"entry_id": entry_id, "reason": "missing"}
            if known[entry_id] != mac:
                return {"entry_id": entry_id, "reason": "replaced"}
        wanted = {int(i) for i, _ in stored["rows"]}
        extra = sorted(r.id for r in today if r.id not in wanted)
        if extra:
            return {"entry_id": extra[0], "reason": "added"}
        if self._chain.seal(day, today) != stored["digest"]:
            return {"entry_id": None, "reason": "seal_mismatch"}
        return None

    @staticmethod
    def _need_zone(*moments: datetime) -> None:
        if any(m.tzinfo is None for m in moments):
            raise ValueError("the range must carry a timezone")

    @staticmethod
    def _whole_days(start: datetime, end: datetime):
        day = start.astimezone(UTC).date()
        while True:
            begin = datetime(day.year, day.month, day.day, tzinfo=UTC)
            if begin + timedelta(days=1) > end:
                return
            if begin >= start:
                yield day
            day += timedelta(days=1)
