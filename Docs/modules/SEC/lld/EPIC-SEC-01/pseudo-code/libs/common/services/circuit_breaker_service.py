"""
@file     libs/common/services/circuit_breaker_service.py
@module   Error handling
@description
  CircuitBreakerService, RetryPolicy.
  In plain words: CircuitBreakerService, RetryPolicy. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/circuit_breaker_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-02
"""

class CircuitBreakerService:
    """
    @class CircuitBreakerService
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-02
    @owasp A10 AC-SEC-PLT-53
    In plain words: CircuitBreakerService, RetryPolicy.
    @dependencies none
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-02 | no contract | A10 AC-SEC-PLT-53
    """

    def allow(self, name):
        """
        @method CircuitBreakerService.allow
        @story US-SEC01-027
        """
        # TODO: Growing retry waits with a stop, a breaker, and a cap on calls at once
        raise NotImplementedError

    def record_success(self, name):
        """
        @method CircuitBreakerService.record_success
        @story US-SEC01-027
        """
        # TODO: Growing retry waits with a stop, a breaker, and a cap on calls at once
        raise NotImplementedError

    def record_failure(self, name):
        """
        @method CircuitBreakerService.record_failure
        @story US-SEC01-027
        """
        # TODO: Growing retry waits with a stop, a breaker, and a cap on calls at once
        raise NotImplementedError

    def next_delay(self, attempt):
        """
        @method CircuitBreakerService.next_delay
        @story US-SEC01-027
        """
        # TODO: Growing retry waits with a stop, a breaker, and a cap on calls at once
        raise NotImplementedError

    def should_retry(self, attempt, error):
        """
        @method CircuitBreakerService.should_retry
        @story US-SEC01-027
        """
        # TODO: Growing retry waits with a stop, a breaker, and a cap on calls at once
        raise NotImplementedError

