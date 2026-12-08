"""
@file     libs/ml_runtime/services/inference_pool_service.py
@module   Input handling
@description
  _reject_when_full. Fixed worker count from LimitSettings (default: cores minus one) and a bounded waiting line.
  In plain words: _reject_when_full. Fixed worker count from LimitSettings (default: cores minus one) and a bounded waiting line. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/ml_runtime/services/inference_pool_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-002
@subtask  ST-API09-002-BE-01
"""

class InferencePoolService:
    """
    @class InferencePoolService
    @story US-API09-002
    @subtask ST-API09-002-BE-01
    @owasp A04 AC-SEC-API-09-01
    In plain words: _reject_when_full. Fixed worker count from LimitSettings (default: cores minus one) and a bounded waiting line.
    @dependencies ml_runtime
    Class RTM: US-API09-002 | ST-API09-002-BE-01 | no contract | A04 AC-SEC-API-09-01
    """

    def submit(self):
        """
        @method InferencePoolService.submit
        @story US-API09-002
        """
        # TODO: step 1: If running plus waiting is at the limit, `_reject_when_full` raises `ServiceBusyException` (control A04). (uses LimitSettings)
        # TODO: step 2: Otherwise put the job in the waiting line and return a future. (uses thread pool owned by `ml_runtime`)
        # TODO: step 3: The caller awaits with a time-out; on time-out the job is dropped and its buffers cleared (EPIC-API-07). (uses PhotoBufferService.hold)
        raise NotImplementedError

    def queue_depth(self):
        """
        @method InferencePoolService.queue_depth
        @story US-API09-002
        """
        # TODO: Bounded work under attack: excess refused with 429 or 503, service stays up, health answers
        raise NotImplementedError

