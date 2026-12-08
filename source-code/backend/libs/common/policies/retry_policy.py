"""
@file     libs/common/policies/retry_policy.py
@module   Configuration and delivery
@description
  Growing waits between tries and a stop after a stated number; only timeouts and 5xx are retried.
  In plain words: says how long to wait before the next try (0.2, 0.4, 0.8 seconds), when to stop (3 tries)
  and which failures are worth another try.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/retry_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-02
"""


class RetryPolicy:
    """
    @class RetryPolicy
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-02
    @owasp A10 AC-SEC-PLT-53
    In plain words: growing retry waits with a stop (suggested values: 3 tries, base wait 0.2 seconds, doubling).
    @dependencies none
    Class RTM: US-SEC01-027 | ST-SEC01-027-BE-02 | no contract | A10 AC-SEC-PLT-53
    """

    def __init__(self, max_tries: int = 3, base_delay: float = 0.2) -> None:
        self.max_tries = max_tries
        self.base_delay = base_delay

    def next_delay(self, attempt: int) -> float:
        """
        @method RetryPolicy.next_delay
        @story US-SEC01-027
        Seconds to wait after the given failed try (1-based): base, then doubling (0.2, 0.4, 0.8).
        """
        return self.base_delay * (2 ** (max(attempt, 1) - 1))

    def should_retry(self, attempt: int, error: BaseException) -> bool:
        """
        @method RetryPolicy.should_retry
        @story US-SEC01-027
        True only while tries remain and the error is a timeout or a 5xx answer.
        """
        return attempt < self.max_tries and self._retryable(error)

    @staticmethod
    def _retryable(error: BaseException) -> bool:
        if isinstance(error, TimeoutError):
            return True
        status = getattr(error, "status_code", getattr(error, "status", None))
        return isinstance(status, int) and not isinstance(status, bool) and 500 <= status <= 599
