"""
@file     libs/accounts/services/auth_settings_service.py
@module   Input handling
@description
  AuthSettingsService: the lock limit and the idle limit, read and changed without a code change.
  In plain words: defaults 5 failed tries and 15 idle minutes; a change must be inside a range and is written to the audit.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/auth_settings_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-02
@contract -
"""
from typing import Any, Protocol

from libs.audit import AuditAction
from libs.common import InvalidRequestException

DEFAULTS = {"lock_limit": 5, "idle_minutes": 15}
RANGES = {"lock_limit": (3, 20), "idle_minutes": (5, 60)}


class AuthSettingsStore(Protocol):
    """Where the two values are kept (a table or the settings file)."""

    async def read(self) -> dict[str, int] | None: ...

    async def write(self, values: dict[str, int], actor: str = "platform") -> None: ...


class AuthSettingsService:
    """
    @class AuthSettingsService
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-02
    In plain words: `current` gives the two limits; `record_if_changed` stores a change and audits it.
    @dependencies AuthSettingsStore, AuditWriterPort
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-02 | no contract
    """

    def __init__(self, store: AuthSettingsStore, audit: Any) -> None:
        self._store, self._audit = store, audit

    async def current(self) -> dict[str, int]:
        """
        @method AuthSettingsService.current
        @story US-LGN01-005
        Stored values over the defaults; a stored value outside its range is ignored (the default is used).
        """
        stored = await self._store.read() or {}
        return {k: stored[k] if _ok(k, stored.get(k)) else d for k, d in DEFAULTS.items()}

    async def record_if_changed(self, actor: str, new: dict[str, Any]) -> dict[str, dict[str, int]]:
        """
        @method AuthSettingsService.record_if_changed
        @story US-LGN01-005
        Checks every named value, stores them and audits one row only when something really changed.
        Returns {name: {"old": x, "new": y}} for the values that changed (empty when nothing did).
        """
        bad = [(k, "range" if k in RANGES else "unknown") for k, v in new.items() if not _ok(k, v)]
        if bad:
            raise InvalidRequestException(bad)
        before = await self.current()
        changed = {k: {"old": before[k], "new": v} for k, v in new.items() if v != before[k]}
        if changed:
            await self._store.write({k: c["new"] for k, c in changed.items()}, actor)
            await self._audit.record(actor, AuditAction.ADMIN_ACTION, "auth_settings", "ok", details={"changed": changed})
        return changed


def _ok(name: str, value: Any) -> bool:
    if name not in RANGES or isinstance(value, bool) or not isinstance(value, int):
        return False
    low, high = RANGES[name]
    return low <= value <= high
