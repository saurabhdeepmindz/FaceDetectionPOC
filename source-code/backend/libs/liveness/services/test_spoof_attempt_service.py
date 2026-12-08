"""
@file     libs/liveness/services/test_spoof_attempt_service.py
@module   Device API: live person
@description
  Tests of the repeated-spoof alert.
  In plain words: an alert at 5 in a minute, once; a failing counter or alert never changes the refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/test_spoof_attempt_service.py
@lld-synced v0.1
@status   built
@story    US-API03-008
@subtask  ST-API03-008-BE-02
@contract C-API03-01
"""

from libs.cache import InMemoryCacheStore
from libs.liveness import SPOOF_CODES, SpoofAttemptService


def service(store=None, alerts=None):
    log = [] if alerts is None else alerts
    return SpoofAttemptService(store or InMemoryCacheStore(), lambda tenant, key, count: log.append((tenant, key, count))), log


class TestSpoofAttempts:
    """
    @class TestSpoofAttempts
    @story US-API03-008
    @subtask ST-API03-008-BE-02
    In plain words: the tests of the repeated-spoof alert.
    """

    def test_alert_at_five_in_a_minute_once(self):
        """
        @tc TC-API03-008-S02
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-18
        """
        svc, alerts = service()
        counts = [svc.record_refusal("t1", "fdk_a") for _ in range(7)]
        assert counts == [1, 2, 3, 4, 5, 6, 7] and alerts == [("t1", "fdk_a", 5)]

    def test_counters_are_per_key_and_per_tenant(self):
        """
        @tc TC-API03-008-P02
        @story US-API03-008
        """
        svc, alerts = service()
        for _ in range(4):
            svc.record_refusal("t1", "fdk_a")
            svc.record_refusal("t1", "fdk_b")
            svc.record_refusal("t2", "fdk_a")
        assert alerts == []

    def test_the_window_restarts_after_a_minute(self):
        """
        @tc TC-API03-008-J02
        @story US-API03-008
        """
        store = InMemoryCacheStore()
        svc, alerts = service(store)
        for _ in range(4):
            svc.record_refusal("t1", "fdk_a")
        store.now += 61
        assert svc.record_refusal("t1", "fdk_a") == 1 and alerts == []

    def test_a_failing_counter_or_alert_never_raises(self):
        """
        @tc TC-API03-008-S03
        @story US-API03-008
        """
        store = InMemoryCacheStore()
        svc, _ = service(store)
        store.fail = True
        assert svc.record_refusal("t1", "fdk_a") is None

        def broken(tenant, key, count):
            raise OSError("mail down")

        later = SpoofAttemptService(InMemoryCacheStore(), broken)
        assert [later.record_refusal("t1", "k") for _ in range(5)][-1] is None

    def test_only_spoof_codes_count(self):
        """
        @tc TC-API03-008-J01
        @story US-API03-008
        """
        svc, _ = service()
        assert all(svc.is_spoof(c) for c in SPOOF_CODES) and not svc.is_spoof("TOO_BLURRY") and not svc.is_spoof(None)
