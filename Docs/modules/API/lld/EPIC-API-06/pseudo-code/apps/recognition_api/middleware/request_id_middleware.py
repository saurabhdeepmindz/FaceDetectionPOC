"""
@file     apps/recognition_api/middleware/request_id_middleware.py
@module   Session and credentials
@description
  Request id and process time on every reply.
  In plain words: Request id and process time on every reply. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/recognition_api/middleware/request_id_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-004
@subtask  ST-API06-004-BE-02
@contract C-API06-04
"""

class RequestIdMiddleware:
    """
    @class RequestIdMiddleware
    @story US-API06-004
    @subtask ST-API06-004-BE-02
    @contract C-API06-04
    In plain words: Request id and process time on every reply.
    @dependencies TracingService.accept_or_create, TracingService.bind_context
    Class RTM: US-API06-004 | ST-API06-004-BE-02 | C-API06-04
    """

    def dispatch(self):
        """
        @method RequestIdMiddleware.dispatch
        @story US-API06-004
        """
        # TODO: step 1: Start a timer; call `accept_or_create` and `bind_context`; store the id in the request state so that the envelope presenter writes `request_id` in the body (same value as the header, AC-API-06-06). (uses `TracingService.accept_or_create`, `TracingService.bind_context`)
        # TODO: step 2: Call the next layer inside a guard so that an exception still produces a response (the handler of EPIC-API-05). (uses `TracingService.accept_or_create`, `TracingService.bind_context`)
        # TODO: step 3: Set `X-Request-Id` and `X-Process-Time-Ms` on the response, whatever the status (401, 413, 429, 503 included, AC-API-06-05). Time is the whole server time in milliseconds with one decimal (Appendix B 9). (uses `TracingService.accept_or_create`, `TracingService.bind_context`)
        raise NotImplementedError

