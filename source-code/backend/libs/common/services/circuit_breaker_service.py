"""
@file     libs/common/services/circuit_breaker_service.py
@module   Configuration and delivery
@description
  A breaker per outside system: after a run of failures it stops calls for a stated time, then lets one
  trial call through.
  In plain words: when an outside system keeps failing, stop calling it for a while so it is not hammered
  and our requests are not held up; try it again carefully after the pause.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/circuit_breaker_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-02
"""
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass


@dataclass
class _State:
    failures: int = 0
    opened_at: float | None = None
    trial_at: float | None = None


class CircuitBreakerService:
    """
    @class CircuitBreakerService
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-02
    @owasp A10 AC-SEC-PLT-53
    In plain words: growing retry waits with a stop, a breaker, and a cap on calls at once (the breaker part).
    @dependencies RetryPolicy
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-02 | no contract | A10 AC-SEC-PLT-53
    """

    def __init__(self, failure_threshold: int = 5, open_seconds: float = 30.0,
                 clock: Callable[[], float] = time.monotonic) -> None:
        self._threshold = failure_threshold
        self._open_seconds = open_seconds
        self._clock = clock
        self._states: dict[str, _State] = {}
        self._lock = threading.Lock()

    def allow(self, name: str) -> bool:
        """
        @method CircuitBreakerService.allow
        @story US-SEC01-027
        True when a call to the named system may go: breaker closed, or open for long enough that one
        trial call (half-open) is let through. While open, False at once.
        """
        with self._lock:
            state = self._states.get(name)
            if state is None or state.opened_at is None:
                return True
            now = self._clock()
            if now - state.opened_at < self._open_seconds:
                return False
            if state.trial_at is not None and now - state.trial_at < self._open_seconds:
                return False
            state.trial_at = now
            return True

    def record_success(self, name: str) -> None:
        """
        @method CircuitBreakerService.record_success
        @story US-SEC01-027
        A good answer closes the breaker and clears the run of failures.
        """
        with self._lock:
            self._states.pop(name, None)

    def record_failure(self, name: str) -> None:
        """
        @method CircuitBreakerService.record_failure
        @story US-SEC01-027
        Counts a failure; at the threshold, or on a failed trial call, the breaker opens for the stated time.
        """
        with self._lock:
            state = self._states.setdefault(name, _State())
            state.failures += 1
            if state.trial_at is not None or state.failures >= self._threshold:
                state.opened_at = self._clock()
                state.trial_at = None
