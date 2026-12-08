"""
@file     tests/security/test_outside_calls.py
@module   Error handling
@description
  Error handling: outside calls time out, retry with back-off and stop on a breaker.
  In plain words: a slow or failing outside system (the stand-in with modes ok, slow and fail) cannot
  hold a request for long, shows no internal detail to the caller, is retried with growing waits and is
  left alone for a while after a run of failures.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_outside_calls.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-04
"""
import threading
import time

import pytest

from config.security_settings import SecuritySettings
from libs.common import (
    FAIL_TEXT,
    CircuitBreakerService,
    OutsideCallService,
    OutsideSystemFake,
    ServiceUnavailableException,
)


class _Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def _wired(timeout: float = 0.1, sleep=None):
    """The wrapper over a stand-in outside system: (service, fake, recorded waits, breaker clock, release)."""
    release = threading.Event()
    fake = OutsideSystemFake(slow_seconds=30, sleep=lambda seconds: release.wait(seconds))
    waits: list[float] = []
    clock = _Clock()
    service = OutsideCallService(SecuritySettings(outside_call_timeout_seconds=timeout),
                                 CircuitBreakerService(clock=clock), sleep or waits.append)
    return service, fake, waits, clock, release


class TestOutsideCalls:
    """
    @class TestOutsideCalls
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-04
    @owasp A10 AC-SEC-PLT-52
    In plain words: the security tests of the outside-call wrapper through the stand-in outside system.
    """

    @pytest.mark.security
    def test_timeout_and_no_internal_detail(self):
        """
        @tc TC-SEC01-027-S01
        @story US-SEC01-027
        @ac AC-SEC01-027-01
        In plain words: a slow outside system is given up after the timeout (the caller is not held for
        the 30 seconds it would take), and a failing one gives only the standard 503 refusal without the
        inner text, host name or chained error.
        """
        service, fake, _, _, release = _wired(timeout=0.1)
        try:
            fake.set_mode("slow")
            started = time.monotonic()
            with pytest.raises(ServiceUnavailableException) as slow:
                service.call("infrared", lambda: fake.invoke({"frame": "synthetic"}))
            assert time.monotonic() - started < 5
            assert slow.value.http_status == 503
        finally:
            release.set()
        service, fake, _, _, release = _wired()
        fake.set_mode("fail")
        with pytest.raises(ServiceUnavailableException) as failed:
            service.call("mail", lambda: fake.invoke({"to": "synthetic"}))
        exc = failed.value
        shown = " ".join([str(exc), exc.message, exc.code, exc.hint or ""])
        assert FAIL_TEXT not in shown and "internal-host" not in shown and "9999" not in shown
        assert exc.http_status == 503 and exc.__cause__ is None and exc.__suppress_context__

    @pytest.mark.security
    def test_retries_wait_longer_then_stop(self):
        """
        @tc TC-SEC01-027-S02
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: a failing outside system is tried three times with waits of 0.2 then 0.4 seconds
        and then left; after five failed tries in a row it is not called for 30 seconds, then one trial
        call goes through and a good answer closes the breaker.
        """
        service, fake, waits, clock, _ = _wired()
        fake.set_mode("fail")
        with pytest.raises(ServiceUnavailableException):
            service.call("keys", lambda: fake.invoke({}))
        assert fake.calls == 3 and waits == [0.2, 0.4]
        with pytest.raises(ServiceUnavailableException):
            service.call("keys", lambda: fake.invoke({}))
        assert fake.calls == 5
        with pytest.raises(ServiceUnavailableException):
            service.call("keys", lambda: fake.invoke({}))
        assert fake.calls == 5, "an open breaker must not call the outside system"
        fake.set_mode("ok")
        clock.now += 31
        assert service.call("keys", lambda: fake.invoke({})) == {"status": "ok"}
        assert service.call("keys", lambda: fake.invoke({})) == {"status": "ok"}
