"""
@file     libs/common/services/test_circuit_breaker_service.py
@module   Configuration and delivery
@description
  Tests of the breaker and the retry policy.
  In plain words: checks that waits grow and stop, that a run of failures opens the breaker for a stated
  time, that one trial call follows, and that success closes it.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_circuit_breaker_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-02
"""
import pytest

from libs.common.policies.retry_policy import RetryPolicy
from libs.common.services.circuit_breaker_service import CircuitBreakerService


class _Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


class _Http5xx(Exception):
    def __init__(self, status_code: int) -> None:
        super().__init__("x")
        self.status_code = status_code


def _fail(breaker: CircuitBreakerService, name: str, times: int) -> None:
    for _ in range(times):
        breaker.record_failure(name)


class TestCircuitBreakerService:
    """
    @class TestCircuitBreakerService
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    @pytest.mark.security
    def test_tc_sec01_027_s02(self):
        """
        @tc TC-SEC01-027-S02
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: retry waits grow (0.2, 0.4, 0.8) and stop after 3 tries; five failures in a row
        open the breaker for 30 seconds, then one trial call goes through.
        """
        policy = RetryPolicy()
        assert [policy.next_delay(n) for n in (1, 2, 3)] == [0.2, 0.4, 0.8]
        assert policy.should_retry(1, TimeoutError()) and policy.should_retry(2, TimeoutError())
        assert not policy.should_retry(3, TimeoutError())
        clock = _Clock()
        breaker = CircuitBreakerService(clock=clock)
        _fail(breaker, "mail", 4)
        assert breaker.allow("mail")
        breaker.record_failure("mail")
        assert not breaker.allow("mail")
        clock.now += 29.9
        assert not breaker.allow("mail")
        clock.now += 0.2
        assert breaker.allow("mail") and not breaker.allow("mail")

    def test_trial_failure_reopens_and_success_closes(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: a failed trial call opens the breaker again for a full pause; a good one closes it.
        """
        clock = _Clock()
        breaker = CircuitBreakerService(clock=clock)
        _fail(breaker, "keys", 5)
        clock.now += 31
        assert breaker.allow("keys")
        breaker.record_failure("keys")
        assert not breaker.allow("keys")
        clock.now += 31
        assert breaker.allow("keys")
        breaker.record_success("keys")
        assert all(breaker.allow("keys") for _ in range(3))
        _fail(breaker, "keys", 4)
        assert breaker.allow("keys")

    def test_breakers_are_per_system(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: an open breaker for one outside system does not block another.
        """
        breaker = CircuitBreakerService(clock=_Clock())
        _fail(breaker, "mail", 5)
        assert not breaker.allow("mail") and breaker.allow("infrared")

    def test_lost_trial_does_not_block_forever(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: if a trial call never reports back, another trial is allowed after one more pause.
        """
        clock = _Clock()
        breaker = CircuitBreakerService(clock=clock)
        _fail(breaker, "mail", 5)
        clock.now += 31
        assert breaker.allow("mail") and not breaker.allow("mail")
        clock.now += 31
        assert breaker.allow("mail")

    def test_only_timeouts_and_5xx_are_retried(self):
        """
        @tc -
        @story US-SEC01-027
        @ac AC-SEC01-027-02
        In plain words: a 503 or a timeout is retried; a 400, a 404 or a plain error is not.
        """
        policy = RetryPolicy()
        assert policy.should_retry(1, _Http5xx(503)) and policy.should_retry(1, TimeoutError())
        assert not any(policy.should_retry(1, e) for e in (_Http5xx(400), _Http5xx(404), ValueError("x")))
