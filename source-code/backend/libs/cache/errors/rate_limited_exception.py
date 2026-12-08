"""
@file     libs/cache/errors/rate_limited_exception.py
@module   Input handling
@description
  Refusal for a caller over its rate limit: reason code RATE_LIMITED (429) with the Retry-After header.
  In plain words: reason code RATE_LIMITED, status 429, fixed message; carries the headers the answer must show.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/errors/rate_limited_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011, US-SEC01-016
@subtask  ST-SEC01-011-BE-04
@contract C-SEC01-01
@owasp   A04 AC-SEC-PLT-21
"""
from libs.common import BaseApiException


class RateLimitedException(BaseApiException):
    """
    @class RateLimitedException
    @story US-SEC01-011, US-SEC01-016
    @subtask ST-SEC01-011-BE-04
    @contract C-SEC01-01
    In plain words: reason code RATE_LIMITED (429); `headers` holds Retry-After and the limit.
    @dependencies BaseApiException
    Class RTM: US-SEC01-011, US-SEC01-016 | ST-SEC01-011-BE-04 | C-SEC01-01
    """

    code = "RATE_LIMITED"
    http_status = 429
    message = "Too many requests. Try again later."

    def __init__(self, retry_after: int = 1, limit: int | None = None, hint: str | None = None) -> None:
        """
        @method RateLimitedException.__init__
        @story US-SEC01-011
        Retry-After is whole seconds, at least 1; the limit, when given, is shown with remaining 0.
        """
        super().__init__(hint)
        self.headers: dict[str, str] = {"Retry-After": str(max(1, int(retry_after)))}
        if limit is not None:
            self.headers["X-RateLimit-Limit"] = str(int(limit))
            self.headers["X-RateLimit-Remaining"] = "0"
