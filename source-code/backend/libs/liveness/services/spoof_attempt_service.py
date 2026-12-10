"""
@file     libs/liveness/services/spoof_attempt_service.py
@module   Device API: live person
@description
  Counts spoof refusals of one key and raises an alert when they repeat.
  In plain words: 5 in a minute (settings) raise one alert; the key is not blocked; a failing counter never changes the refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/spoof_attempt_service.py
@lld-synced v0.1
@status   built
@story    US-API03-008
@subtask  ST-API03-008-BE-01
@contract C-API03-01
"""

import re
from collections.abc import Callable

from config.liveness import LivenessSettings
from libs.cache import CacheStorePort

SPOOF_CODES = frozenset({"STATIC_REPLAY_DETECTED", "SPOOF_DETECTED_PASSIVE_PAD", "SPOOF_DETECTED_MULTI_FRAME_PAD", "PLANAR_MOTION_SPOOF_DETECTED",
                         "BORDERLINE_LOW_MOTION_SPOOF", "SCREEN_GLARE_SPOOF_SUSPECTED", "IR_NO_LIVE_FACE", "IR_FLAT_SURFACE_SPOOF",
                         "HEAD_TURN_CHALLENGE_FAILED"})
STORE_DOWN = (OSError, TimeoutError, RuntimeError)
PLAIN = re.compile(r"[^A-Za-z0-9_-]")


class SpoofAttemptService:
    """
    @class SpoofAttemptService
    @story US-API03-008
    @subtask ST-API03-008-BE-01
    @contract C-API03-01
    @owasp A09 AC-SEC-API-03-18
    In plain words: `record_refusal(tenant_id, key_prefix)` counts one spoof refusal of the key in the current window and, at the
    threshold, calls the alert once. It returns the count, or None when the counter failed. It never raises and never blocks the key.
    @dependencies CacheStorePort, LivenessSettings
    Class RTM: US-API03-008 | ST-API03-008-BE-01 | C-API03-01 | A09 AC-SEC-API-03-18
    """

    def __init__(self, store: CacheStorePort, alert: Callable[[str, str, int], None], settings: LivenessSettings | None = None) -> None:
        self._store, self._alert, self._settings = store, alert, settings or LivenessSettings()

    @staticmethod
    def is_spoof(code: str | None) -> bool:
        """
        @method SpoofAttemptService.is_spoof
        @story US-API03-008
        True for the reason codes that mean a spoof (not for a gate or input refusal).
        """
        return code in SPOOF_CODES

    def record_refusal(self, tenant_id: str, key_prefix: str) -> int | None:
        """
        @method SpoofAttemptService.record_refusal
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-18
        A cache failure, or an alert that fails, never changes the refusal: the call stays refused.
        """
        try:
            count = self._count_in_minute(tenant_id, key_prefix)
            if count == self._settings.spoof_alert_threshold:
                self._alert(tenant_id, key_prefix, count)
        except STORE_DOWN:
            return None
        return count

    def _count_in_minute(self, tenant_id: str, key_prefix: str) -> int:
        """
        @method SpoofAttemptService._count_in_minute
        @story US-API03-008
        One atomic counter per tenant and key; the window starts at the first refusal.
        """
        name = f"spoof:{PLAIN.sub('_', tenant_id)}:{PLAIN.sub('_', key_prefix)}"
        return self._store.incr(name, self._settings.spoof_alert_window_seconds)[0]
