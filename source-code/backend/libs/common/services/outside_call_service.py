"""
@file     libs/common/services/outside_call_service.py
@module   Error handling
@description
  Wraps every call to an outside system: a timeout, bounded retries with growing waits, a breaker per
  system and a cap on calls at once; every failure becomes the standard 503 with no inner message.
  In plain words: a slow or broken outside system cannot hold our requests for long or flood us with
  retries, and the caller never sees what the outside system said.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/outside_call_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-01
"""
import logging
import threading
import time
from collections.abc import Callable
from typing import Any

from config.security_settings import SecuritySettings
from libs.common.errors.service_unavailable_exception import ServiceUnavailableException
from libs.common.policies.retry_policy import RetryPolicy
from libs.common.services.circuit_breaker_service import CircuitBreakerService

log = logging.getLogger("fdapi.outside_call")
MAX_AT_ONCE = 10


def _status_of(error: BaseException) -> int | None:
    status = getattr(error, "status_code", getattr(error, "status", None))
    return status if isinstance(status, int) and not isinstance(status, bool) else None


class OutsideCallService:
    """
    @class OutsideCallService
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-01
    @owasp A10 AC-SEC-PLT-52
    In plain words: timeout, bounded retries, breaker, call cap; failure becomes.
    @dependencies CircuitBreakerService.allow, CircuitBreakerService.record_failure, RetryPolicy.next_delay, SecuritySettings
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-01 | no contract | A10 AC-SEC-PLT-52
    """

    def __init__(self, settings: SecuritySettings, breaker: CircuitBreakerService | None = None,
                 sleep: Callable[[float], None] = time.sleep, max_at_once: int = MAX_AT_ONCE) -> None:
        self._timeout = settings.outside_call_timeout_seconds
        self._retry = RetryPolicy(settings.outside_call_tries, settings.outside_call_base_wait_seconds)
        self._breaker = breaker or CircuitBreakerService(settings.breaker_failures, settings.breaker_open_seconds)
        self._sleep = sleep
        self._max_at_once = max_at_once
        self._slots: dict[str, threading.BoundedSemaphore] = {}
        self._lock = threading.Lock()

    def call(self, name: str, operation: Callable[[], Any]) -> Any:
        """
        @method OutsideCallService.call
        @story US-SEC01-027
        Runs `operation` for the named system: at most the timeout per try, at most the cap at once, not
        at all while the breaker is open, up to the allowed tries with growing waits for timeouts and
        5xx answers. Any failure ends as `ServiceUnavailableException` with no inner message.
        """
        attempt = 0
        while True:
            attempt += 1
            if not self._breaker.allow(name):
                self._refuse(name, "breaker open")
            try:
                result = self._once(name, operation)
            except ServiceUnavailableException:
                raise
            except Exception as error:  # noqa: BLE001
                self._note_failure(name, error)
                if not self._retry.should_retry(attempt, error):
                    self._refuse(name, type(error).__name__)
                self._sleep(self._retry.next_delay(attempt))
            else:
                self._breaker.record_success(name)
                return result

    def _once(self, name: str, operation: Callable[[], Any]) -> Any:
        """One try in a worker thread; waits at most the timeout. The slot is held until the work ends."""
        slot = self._slot(name)
        if not slot.acquire(blocking=False):
            self._refuse(name, "no free slot")
        box: dict[str, Any] = {}

        def work() -> None:
            try:
                box["value"] = operation()
            except BaseException as error:  # noqa: BLE001
                box["error"] = error
            finally:
                slot.release()

        worker = threading.Thread(target=work, name=f"outside-{name}", daemon=True)
        worker.start()
        worker.join(self._timeout)
        if worker.is_alive():
            raise TimeoutError("outside call timed out")
        if "error" in box:
            raise box["error"]
        return box.get("value")

    def _slot(self, name: str) -> threading.BoundedSemaphore:
        with self._lock:
            return self._slots.setdefault(name, threading.BoundedSemaphore(self._max_at_once))

    def _note_failure(self, name: str, error: BaseException) -> None:
        status = _status_of(error)
        if status is not None and 400 <= status <= 499:
            self._breaker.record_success(name)
        else:
            self._breaker.record_failure(name)

    @staticmethod
    def _refuse(name: str, kind: str) -> None:
        log.warning("outside call refused: system=%s kind=%s", name, kind)
        raise ServiceUnavailableException() from None
