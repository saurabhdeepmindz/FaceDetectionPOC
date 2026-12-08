"""
@file     libs/common/services/outside_system_fakes.py
@module   Configuration and delivery
@description
  Stand-in for e-mail, key service and infrared hook with modes ok, slow and fail.
  In plain words: a pretend outside system for tests that can answer, answer slowly, or fail.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/outside_system_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-03
"""
import time
from collections.abc import Callable

from libs.common.errors.outside_system_exception import OutsideSystemException
from libs.common.ports.outside_system_port import OutsideSystemPort

MODES = ("ok", "slow", "fail")
FAIL_TEXT = "synthetic failure at internal-host.example:9999 (stand-in detail that must never reach a caller)"


class OutsideSystemFake(OutsideSystemPort):
    """
    @class OutsideSystemFake
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-03
    In plain words: stand-in outside system; set_mode picks ok, slow or fail; counts the calls it gets.
    @dependencies OutsideSystemPort
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-03 | no contract
    """

    def __init__(self, slow_seconds: float = 10.0, sleep: Callable[[float], None] = time.sleep) -> None:
        self.mode = "ok"
        self.calls = 0
        self.last_request = None
        self._slow_seconds = slow_seconds
        self._sleep = sleep

    def set_mode(self, mode: str) -> None:
        """
        @method OutsideSystemFake.set_mode
        @story US-SEC01-027
        Picks the behaviour of the next calls: "ok", "slow" or "fail".
        """
        if mode not in MODES:
            raise ValueError("mode must be ok, slow or fail")
        self.mode = mode

    def invoke(self, request):
        """
        @method OutsideSystemFake.invoke
        @story US-SEC01-027
        ok answers at once; slow waits (through the injected sleep) and then answers; fail raises a 503
        failure whose text holds stand-in internal detail.
        """
        self.calls += 1
        self.last_request = request
        if self.mode == "fail":
            raise OutsideSystemException(FAIL_TEXT, status_code=503)
        if self.mode == "slow":
            self._sleep(self._slow_seconds)
        return {"status": "ok"}
