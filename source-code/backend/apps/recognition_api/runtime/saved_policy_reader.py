"""
@file     apps/recognition_api/runtime/saved_policy_reader.py
@module   Platform runtime
@description
  Reads the tenant's saved match values for the device API checks.
  In plain words: what the Administrator saved on the Match Strictness and Policy page (strictness, face size, head angle) is used by the checks of that tenant;
  a saved change is used within 30 seconds; a tenant that never saved, or a read that fails, gets the platform defaults (the checks never stop because of this read).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none (R84)
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-004
@subtask  ST-TEN06-001-BE-07
"""
import logging
import time
import uuid
from collections.abc import Callable
from dataclasses import replace
from typing import Any

from libs.pipeline import DefaultPolicyReader, GateProfilePolicy, TenantCheckPolicy

log = logging.getLogger("fdapi.saved_policy")
KEEP_SECONDS = 30.0


FRAME_NAMES = {"min_face_height_percent": "min_height_pct", "max_centre_offset_percent": "max_centre_offset_pct", "max_yaw_deg": "max_yaw", "max_pitch_deg": "max_pitch", "max_roll_deg": "max_roll"}  # R133: tenant limit -> inspect-frame limit


def _tenant_limits(values: Any) -> dict[str, int]:
    """The gate limits the tenant set for itself (R133); none when the values carry none."""
    getter = getattr(values, "gate_limits", None)
    return getter() if callable(getter) else {}


class SavedPolicyReader:
    """
    @class SavedPolicyReader
    @story US-TEN06-001, US-TEN06-004
    @subtask ST-TEN06-001-BE-07
    In plain words: `await prepare(tenant_id)` loads the saved values (at most one database read per tenant in 30 seconds); `read(tenant_id)` then gives the check policy
    (the saved strictness, face size and head angle on top of the platform defaults); `profile_for` gives the gate profile and `gate_limits` the inspect-frame limits of the tenant.
    The tenant always comes from the key, never from the request.
    @dependencies PolicyService.values_for_checks, DefaultPolicyReader, GateProfilePolicy
    Class RTM: US-TEN06-004 | ST-TEN06-001-BE-07 | no contract | no owasp
    """

    def __init__(self, values_for: Callable[[uuid.UUID], Any], base: DefaultPolicyReader | None = None, clock: Callable[[], float] = time.monotonic,
                 keep_seconds: float = KEEP_SECONDS, group_limits_for: Callable[[uuid.UUID], Any] | None = None) -> None:
        self._values_for, self._base, self._clock, self._keep = values_for, base or DefaultPolicyReader(), clock, keep_seconds
        self._seen: dict[str, tuple[float, Any]] = {}
        self._group_limits_for = group_limits_for  # R122: tenant id -> {group id: {limit: value}}, read with the same 30-second keep
        self._groups: dict[str, tuple[float, dict[str, dict[str, float]]]] = {}

    async def _prepare_groups(self, tenant_id: str) -> None:
        """Loads the tenant's group limits on the same 30-second rhythm; a failed read keeps the last ones (or none) and tries again in 5 seconds."""
        if self._group_limits_for is None:
            return
        held, now = self._groups.get(tenant_id), self._clock()
        if held is not None and now - held[0] < self._keep:
            return
        try:
            self._groups[tenant_id] = (now, await self._group_limits_for(uuid.UUID(tenant_id)))
        except Exception:  # noqa: BLE001 - a failed read must never stop a check; the last or standard limits are used
            log.warning("group gate limits read failed; the last or standard limits are used")
            self._groups[tenant_id] = (now - self._keep + 5.0, held[1] if held else {})

    async def prepare(self, tenant_id: str) -> None:
        """Loads the saved values when none are held or they are older than 30 seconds; a failed read keeps the last values (or none)."""
        await self._prepare_groups(tenant_id)
        held = self._seen.get(tenant_id)
        now = self._clock()
        if held is not None and now - held[0] < self._keep:
            return
        try:
            values = await self._values_for(uuid.UUID(tenant_id))
        except Exception:  # noqa: BLE001 - a failed read must never stop a check; the last or default values are used
            log.warning("saved policy read failed; the last or default values are used")
            self._seen[tenant_id] = (now - self._keep + 5.0, held[1] if held else None)  # try again in 5 seconds
            return
        self._seen[tenant_id] = (now, values)

    def _values(self, tenant_id: str) -> Any:
        held = self._seen.get(tenant_id)
        return held[1] if held else None

    def read(self, tenant_id: str) -> TenantCheckPolicy:
        values = self._values(tenant_id)
        base = self._base.read(tenant_id)
        if values is None:
            return base
        return replace(base, threshold=float(values.match_threshold), min_face_px=int(values.min_face_px), max_head_angle_deg=int(values.max_head_angle_deg))

    def profile_for(self, tenant_id: str) -> Any:
        values = self._values(tenant_id)
        if values is None:
            return None
        return GateProfilePolicy().with_saved(int(values.min_face_px), int(values.max_head_angle_deg), _tenant_limits(values))

    def pass_mark_for(self, tenant_id: str) -> float | None:
        """The tenant's saved live-person pass mark, or None when nothing is saved (the platform limits apply)."""
        values = self._values(tenant_id)
        return None if values is None else float(values.liveness_threshold)

    def gate_limits(self, tenant_id: str, group_id: str | None) -> dict[str, float]:
        """Overrides for the inspect-frame limits: the tenant's saved face size and head angle, then the limits the group set for itself."""
        values = self._values(tenant_id)
        base: dict[str, float] = {}
        if values is not None:
            angle = float(values.max_head_angle_deg)
            base = {"min_height_px": float(values.min_face_px), "max_yaw": angle, "max_pitch": angle}
            base.update({FRAME_NAMES[k]: float(v) for k, v in _tenant_limits(values).items()})  # R133: the limits the tenant set for itself replace the one angle where they are set
        held = self._groups.get(tenant_id)
        mine = held[1].get(group_id) if held is not None and isinstance(group_id, str) else None
        return {**base, **mine} if mine else base  # the group's own limits sit on top of the tenant's values (R122)

    PROFILE_FIELDS = {"min_height_pct": "min_face_height_pct", "min_height_px": "min_face_height_px", "max_centre_offset_pct": "max_center_offset_pct",
                      "max_yaw": "max_yaw", "max_pitch": "max_pitch", "max_roll": "max_roll"}  # group limit name -> GateProfile field (dominance and confidence belong to the guide only)

    def profile_overrides(self, tenant_id: str, group_id: str | None) -> dict[str, float]:
        """The limits the call's group set for itself, under the names of the capture gate's profile (R125); {} for no group or none set."""
        held = self._groups.get(tenant_id)
        mine = held[1].get(group_id) if held is not None and isinstance(group_id, str) else None
        if not mine:
            return {}
        return {self.PROFILE_FIELDS[k]: (int(v) if k == "min_height_px" else float(v)) for k, v in mine.items() if k in self.PROFILE_FIELDS}

    def limits(self) -> "SavedGateLimits":
        """The inspect-frame view of the same saved values (a limits reader with `prepare` and `read`)."""
        return SavedGateLimits(self)


class SavedGateLimits:
    """
    @class SavedGateLimits
    @story US-TEN06-003
    @subtask ST-TEN06-001-BE-07
    In plain words: the limits reader of the inspect-frame service; it shares the saved values and the 30-second keep of the policy reader.
    Class RTM: US-TEN06-003 | ST-TEN06-001-BE-07 | no contract | no owasp
    """

    def __init__(self, reader: SavedPolicyReader) -> None:
        self._reader = reader

    async def prepare(self, tenant_id: str) -> None:
        await self._reader.prepare(tenant_id)

    def read(self, tenant_id: str, group_id: str | None) -> dict[str, float]:
        return self._reader.gate_limits(tenant_id, group_id)
