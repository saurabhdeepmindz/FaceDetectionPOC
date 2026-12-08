"""
@file     libs/audit/services/audit_chain_service.py
@module   Audit and logging
@description
  Row MAC and daily seal of the audit log (DR-18): HMAC-SHA256 over a canonical form, key from settings.
  In plain words: gives every audit entry a MAC and gives every day a seal over all its entries.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_chain_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-04
"""
import hashlib
import hmac
import json
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from config.security_settings import SecuritySettings

ENTRY_FIELDS = ("tenant_id", "actor", "action", "target", "result", "details")


class AuditChainService:
    """
    @class AuditChainService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-04
    @owasp A08 AC-SEC-PLT-45
    In plain words: HMAC-SHA256 over a canonical form.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-04 | no contract | A08 AC-SEC-PLT-45
    """

    def __init__(self, settings: SecuritySettings) -> None:
        secret = settings.audit_hmac_key
        if secret is None or not secret.get_secret_value():
            raise ValueError("the audit key is not set")
        self._key = secret.get_secret_value().encode("utf-8")

    def link(self, previous_hash: str | None, entry: Any) -> str:
        """
        @method AuditChainService.link
        @story US-SEC01-018
        Returns the row MAC of the entry. DR-18: there is no hash chain, so `previous_hash` is not used;
        the name and place are kept from the LLD.
        """
        return self.row_mac(entry)

    def row_mac(self, entry: Any) -> str:
        """
        MAC over tenant, actor, action, target, result, details and time (UTC). The id is not part of it
        because it is not known when the MAC is made; the daily seal binds the ids.
        """
        body = {name: self._text(_field(entry, name)) for name in ENTRY_FIELDS}
        body["created_at"] = self._utc(_field(entry, "created_at"))
        return self._mac(body)

    def matches(self, entry: Any) -> bool:
        """True when the stored `row_mac` equals the MAC recomputed now (constant-time compare)."""
        stored = _field(entry, "row_mac") or ""
        return hmac.compare_digest(str(stored), self.row_mac(entry))

    def seal(self, day: date, entries: Iterable[Any]) -> str:
        """
        Daily seal: MAC over the day, the count and every (id, row MAC) pair in id order. A changed,
        removed, added or swapped entry gives another seal.
        """
        pairs = sorted((int(_field(e, "id")), str(_field(e, "row_mac"))) for e in entries)
        return self._mac({"day": day.isoformat(), "count": len(pairs), "rows": pairs})

    def _mac(self, body: dict) -> str:
        canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), default=str, ensure_ascii=True)
        return hmac.new(self._key, canonical.encode("utf-8"), hashlib.sha256).hexdigest()

    @staticmethod
    def _text(value: Any) -> Any:
        return None if value is None else json.loads(json.dumps(value, sort_keys=True, default=str))

    @staticmethod
    def _utc(moment: Any) -> str:
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise ValueError("the entry time must carry a timezone")
        return moment.astimezone(UTC).isoformat(timespec="microseconds")


def _field(entry: Any, name: str) -> Any:
    return entry[name] if isinstance(entry, dict) else getattr(entry, name)
