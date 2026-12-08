"""
@file     libs/common/services/outside_call_service.py
@module   Error handling
@description
  timeout, bounded retries, breaker, call cap; failure becomes.
  In plain words: timeout, bounded retries, breaker, call cap; failure becomes. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/outside_call_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-01
"""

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

    def call(self, name, operation):
        """
        @method OutsideCallService.call
        @story US-SEC01-027
        """
        # TODO: step 1: Wait at most the timeout of the named system (uses `SecuritySettings`)
        # TODO: step 2: Take a slot from the call cap (bulkhead); no slot is a `ServiceUnavailableException` (uses semaphore per name)
        # TODO: step 3: Ask the breaker first; when open, fail at once (uses `CircuitBreakerService.allow`)
        # TODO: step 4: Retry with growing waits (0.2, 0.4, 0.8 seconds) up to 3 tries, only for timeouts and 5xx (uses `RetryPolicy.next_delay`)
        # TODO: step 5: Record success or failure; at the end raise `ServiceUnavailableException` with no inner message (uses `CircuitBreakerService.record_failure`)
        raise NotImplementedError

