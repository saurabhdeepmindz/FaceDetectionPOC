"""
@file     libs/observability/services/tracing_service.py
@module   Session and credentials
@description
  Request id and process time on every reply.
  In plain words: Request id and process time on every reply. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/observability/services/tracing_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-004
@subtask  ST-API06-004-BE-01
@contract C-API06-04
"""

class TracingService:
    """
    @class TracingService
    @story US-API06-004
    @subtask ST-API06-004-BE-01
    @contract C-API06-04
    @owasp A03 AC-SEC-API-06-03
    In plain words: Request id and process time on every reply.
    @dependencies LogMaskingService.filter, SafeHeaderService.clean_request_id
    Class RTM: US-API06-004 | ST-API06-004-BE-01 | C-API06-04 | A03 AC-SEC-API-06-03
    """

    def accept_or_create(self):
        """
        @method TracingService.accept_or_create
        @story US-API06-004
        """
        # TODO: step 1: Read the caller's `X-Request-Id`; give it to `SafeHeaderService.clean_request_id` (EPIC-API-05). (uses `SafeHeaderService.clean_request_id`)
        # TODO: step 2: Control (A03, A09, AC-SEC-API-06-03): a value with a line break, over 64 characters or with unsafe characters is replaced by a new id (`req_` plus a random token from the platform secure-token helper); no extra header or log line can appear. (uses `SafeHeaderService.clean_request_id`)
        # TODO: step 3: Return the id. (uses `SafeHeaderService.clean_request_id`)
        raise NotImplementedError

    def bind_context(self):
        """
        @method TracingService.bind_context
        @story US-API06-004
        """
        # TODO: step 1: Set the id in the logging context (a context variable) so every log row of the request carries it (AC-API-06-07). `bind_tenant` adds the tenant id after the key check. (uses `LogMaskingService.filter`)
        raise NotImplementedError

    def bind_tenant(self):
        """
        @method TracingService.bind_tenant
        @story US-API06-004
        """
        # TODO: A caller-supplied X-Request-Id with line breaks, over the length or unsafe is replaced by a generated id
        raise NotImplementedError

