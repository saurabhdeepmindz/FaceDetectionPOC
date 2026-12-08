"""
@file     apps/recognition_api/middleware/rate_limit_header_middleware.py
@module   Configuration and delivery
@description
  Rate limit headers and HTTPS-only rule.
  In plain words: Rate limit headers and HTTPS-only rule. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/middleware/rate_limit_header_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-005
@subtask  ST-API05-005-BE-02
@contract C-API05-05
"""

class RateLimitHeaderMiddleware:
    """
    @class RateLimitHeaderMiddleware
    @story US-API05-005
    @subtask ST-API05-005-BE-02
    @contract C-API05-05
    In plain words: Rate limit headers and HTTPS-only rule.
    @dependencies none
    Class RTM: US-API05-005 | ST-API05-005-BE-02 | C-API05-05
    """

    def dispatch(self):
        """
        @method RateLimitHeaderMiddleware.dispatch
        @story US-API05-005
        """
        # TODO: step 1: After the call, copy `X-RateLimit-Limit` and `X-RateLimit-Remaining` from the request state to every reply, including 401 and 429 where they are known.
        raise NotImplementedError

