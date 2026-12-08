"""
@file     apps/recognition_api/middleware/transport_guard_middleware.py
@module   Configuration and delivery
@description
  refuses or redirects plain HTTP in production; one file in each app.
  In plain words: refuses or redirects plain HTTP in production; one file in each app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/transport_guard_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-03
"""

class TransportGuardMiddleware:
    """
    @class TransportGuardMiddleware
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-03
    In plain words: refuses or redirects plain HTTP in production; one file in each app.
    @dependencies none
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-03 | no contract
    """

    def __call__(self, scope, receive, send):
        """
        @method TransportGuardMiddleware.__call__
        @story US-SEC01-020
        """
        # TODO: steps of TransportGuardMiddleware.__call__ as the LLD slice describes them
        raise NotImplementedError

