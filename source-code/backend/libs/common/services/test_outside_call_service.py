"""
@file     libs/common/services/test_outside_call_service.py
@module   Error handling
@description
  Tests of the outside-call wrapper.
  In plain words: checks that a slow or failing outside system cannot hold a request for long, that
  retries wait longer each time and stop, that the breaker and the call cap work, and that the caller
  never sees the inner message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_outside_call_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-01
"""
import threading

import pytest

from config.security_settings import SecuritySettings
from libs.common.errors.outside_system_exception import OutsideSystemException
from libs.common.errors.service_unavailable_exception import ServiceUnavailableException
from libs.common.services.circuit_breaker_service import CircuitBreakerService
from libs.common.services.outside_call_service import OutsideCallService

INNER = "synthetic failure at internal-host.example:9999"


class _Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


class _Op:
    """A stand-in operation that fails with the given errors in turn, then answers."""

    def __init__(self, *errors: BaseException) -> None:
        self.errors = list(errors)
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.errors:
            raise self.errors.pop(0)
        return "answer"


def _service(**kw):
    waits: list[float] = []
    clock = _Clock()
    settings = SecuritySettings(outside_call_timeout_seconds=kw.pop("timeout", 1.0))
    breaker = CircuitBreakerService(clock=clock)
    service = OutsideCallService(settings, breaker, waits.append, kw.pop("cap", 10))
    return service, waits, clock


def _five_xx() -> OutsideSystemException:
    return OutsideSystemException(INNER, status_code=503)


class TestOutsideCallService:
    """
    @class TestOutsideCallService
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-01
    In plain words: the tests of the outside-call wrapper.
    """

    def test_a_good_answer_is_returned_at_once(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-01
        In plain words: when the outside system answers, the caller gets the answer after one try.
        """
        service, waits, _ = _service()
        op = _Op()
        assert service.call("mail", op) == "answer"
        assert op.calls == 1 and waits == []

    @pytest.mark.security
    def test_tc_sec01_027_s01(self):
        """
        @tc TC-SEC01-027-S01
        @story US-SEC01-027
        @ac AC-SEC01-027-01
        In plain words: a failing outside system gives the caller only the standard 503 refusal; the
        inner text, the host name and the chained error never reach the caller.
        """
        service, _, _ = _service()
        with pytest.raises(ServiceUnavailableException) as caught:
            service.call("mail", _Op(_five_xx(), _five_xx(), _five_xx()))
        exc = caught.value
        assert exc.http_status == 503 and exc.code == "SERVICE_UNAVAILABLE"
        assert INNER not in str(exc) and "internal-host" not in exc.message
        assert exc.__cause__ is None and exc.__suppress_context__

    def test_retries_wait_longer_then_stop_after_three_tries(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: waits of 0.2 and 0.4 seconds between three tries, then a refusal.
        """
        service, waits, _ = _service()
        op = _Op(_five_xx(), _five_xx(), _five_xx(), _five_xx())
        with pytest.raises(ServiceUnavailableException):
            service.call("mail", op)
        assert op.calls == 3 and waits == [0.2, 0.4]

    def test_a_server_error_then_an_answer_is_retried(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: one 5xx followed by a good answer returns the answer.
        """
        service, waits, _ = _service()
        assert service.call("mail", _Op(_five_xx())) == "answer"
        assert waits == [0.2]

    def test_a_client_error_is_not_retried(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: a 400 answer or a plain error is not worth another try.
        """
        service, waits, _ = _service()
        for err in (OutsideSystemException(INNER, status_code=400), ValueError(INNER)):
            op = _Op(err)
            with pytest.raises(ServiceUnavailableException):
                service.call("mail", op)
            assert op.calls == 1
        assert waits == []

    @pytest.mark.security
    def test_a_slow_system_is_given_up_after_the_timeout(self):
        """
        @tc TC-SEC01-027-S01
        @story US-SEC01-027
        @ac AC-SEC01-027-01
        In plain words: an operation that does not answer within the timeout is given up; the caller
        waits about the timeout per try, not for the operation.
        """
        release = threading.Event()
        service, waits, _ = _service(timeout=0.05)
        try:
            with pytest.raises(ServiceUnavailableException):
                service.call("infrared", lambda: release.wait(30))
        finally:
            release.set()
        assert waits == [0.2, 0.4]

    @pytest.mark.security
    def test_the_breaker_opens_then_fails_at_once_then_allows_one_trial(self):
        """
        @tc TC-SEC01-027-S02
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: after five failed tries in a row the system is not called for 30 seconds; then one
        trial call goes through and a good answer closes the breaker.
        """
        service, _, clock = _service()
        for _ in range(2):
            with pytest.raises(ServiceUnavailableException):
                service.call("mail", _Op(*[_five_xx()] * 3))
        blocked = _Op()
        with pytest.raises(ServiceUnavailableException):
            service.call("mail", blocked)
        assert blocked.calls == 0
        assert service.call("keys", _Op()) == "answer"
        clock.now += 31
        assert service.call("mail", _Op()) == "answer"
        assert service.call("mail", _Op()) == "answer"

    @pytest.mark.security
    def test_calls_at_once_are_capped_per_system(self):
        """
        @tc TC-SEC01-027-S02
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: while the one allowed call is still running, a second call to the same system
        is refused at once; another system is not affected.
        """
        started, release = threading.Event(), threading.Event()
        service, _, _ = _service(cap=1, timeout=5.0)

        def hold():
            started.set()
            release.wait(30)
            return "late"

        worker = threading.Thread(target=lambda: service.call("infrared", hold))
        worker.start()
        try:
            assert started.wait(5)
            second = _Op()
            with pytest.raises(ServiceUnavailableException):
                service.call("infrared", second)
            assert second.calls == 0
            assert service.call("mail", _Op()) == "answer"
        finally:
            release.set()
            worker.join(5)
