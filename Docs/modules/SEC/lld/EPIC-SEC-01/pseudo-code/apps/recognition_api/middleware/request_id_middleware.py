"""
@file     apps/recognition_api/middleware/request_id_middleware.py
@module   Configuration and delivery
@description
  sets the request id (context and ); one file in each app.
  In plain words: sets the request id (context and ); one file in each app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/request_id_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-01
"""

class RequestIdMiddleware:
    """
    @class RequestIdMiddleware
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-01
    In plain words: sets the request id (context and ); one file in each app.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-01 | no contract
    """

    def __call__(self, scope, receive, send):
        """
        @method RequestIdMiddleware.__call__
        @story US-SEC01-026
        """
        # TODO: steps of RequestIdMiddleware.__call__ as the LLD slice describes them
        raise NotImplementedError

