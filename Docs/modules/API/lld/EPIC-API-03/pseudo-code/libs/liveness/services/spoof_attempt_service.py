"""
@file     libs/liveness/services/spoof_attempt_service.py
@module   Configuration and delivery
@description
  Tenant Admin sees every live-person call and repeated spoof attempts in the log.
  In plain words: Tenant Admin sees every live-person call and repeated spoof attempts in the log. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/spoof_attempt_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-008
@subtask  ST-API03-008-BE-01
@contract C-API03-01
"""

class SpoofAttemptService:
    """
    @class SpoofAttemptService
    @story US-API03-008
    @subtask ST-API03-008-BE-01
    @contract C-API03-01
    @owasp A09 AC-SEC-API-03-18
    In plain words: Tenant Admin sees every live-person call and repeated spoof attempts in the log.
    @dependencies none
    Class RTM: US-API03-008 | ST-API03-008-BE-01 | C-API03-01 | A09 AC-SEC-API-03-18
    """

    def record_refusal(self):
        """
        @method SpoofAttemptService.record_refusal
        @story US-API03-008
        """
        # TODO: step 1: A spoof refusal is raised by the check; the pipeline calls this method with the tenant and key prefix. (uses LivenessOnlyPipelineService.run)
        # TODO: step 2: Count refusals of this key in the current minute (counter in the cache). (uses SpoofAttemptService._count_in_minute)
        # TODO: step 3: At 5 in a minute (suggested threshold, a setting) raise an alert to the owner. The refusals are already in the tenant's log; the key is not blocked. (uses MetricsService.raise_alert)
        # TODO: step 4: A cache failure here never changes the refusal: the call stays refused. (uses SpoofAttemptService.record_refusal)
        raise NotImplementedError

    def _count_in_minute(self):
        """
        @method SpoofAttemptService._count_in_minute
        @story US-API03-008
        """
        # TODO: Repeated spoof refusals from one key (5 in a minute) raise an alert to the owner and show in the tenant log; the key is not blocked by this alone
        raise NotImplementedError

