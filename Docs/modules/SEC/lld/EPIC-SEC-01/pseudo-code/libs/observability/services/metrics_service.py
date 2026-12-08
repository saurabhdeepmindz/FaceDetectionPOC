"""
@file     libs/observability/services/metrics_service.py
@module   Audit and logging
@description
  (validated, else new).
  In plain words: (validated, else new). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/observability/services/metrics_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-019, US-SEC01-026
@subtask  ST-SEC01-019-BE-01
"""

class MetricsService:
    """
    @class MetricsService
    @story US-SEC01-019, US-SEC01-026
    @subtask ST-SEC01-019-BE-01
    @owasp A09 AC-SEC-PLT-49
    In plain words: (validated, else new).
    @dependencies prometheus-client
    Class RTM: US-SEC01-019, US-SEC01-026 | ST-SEC01-019-BE-01 | no contract | A09 AC-SEC-PLT-49
    """

    def count_failed_sign_in(self, role_scope):
        """
        @method MetricsService.count_failed_sign_in
        @story US-SEC01-019, US-SEC01-026
        """
        # TODO: step 1: Increment `fdapi_failed_sign_in_total{role_scope}`; alert rules read it (uses `prometheus-client`)
        raise NotImplementedError

    def count_key_rejected(self, reason):
        """
        @method MetricsService.count_key_rejected
        @story US-SEC01-019, US-SEC01-026
        """
        # TODO: Alert on repeated failed sign-ins or unusual key use
        raise NotImplementedError

    def count_refusal(self, route):
        """
        @method MetricsService.count_refusal
        @story US-SEC01-019, US-SEC01-026
        """
        # TODO: Alert on repeated failed sign-ins or unusual key use
        raise NotImplementedError

    def new_request_id(self):
        """
        @method MetricsService.new_request_id
        @story US-SEC01-019, US-SEC01-026
        """
        # TODO: Alert on repeated failed sign-ins or unusual key use
        raise NotImplementedError

    def accept_request_id(self, header):
        """
        @method MetricsService.accept_request_id
        @story US-SEC01-019, US-SEC01-026
        """
        # TODO: Alert on repeated failed sign-ins or unusual key use
        raise NotImplementedError

