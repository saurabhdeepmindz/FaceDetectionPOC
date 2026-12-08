"""
@file     libs/pipeline/services/stage_timer_service.py
@module   Audit and logging
@description
  Stage timings in each recognition reply.
  In plain words: Stage timings in each recognition reply. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/pipeline/services/stage_timer_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-005
@subtask  ST-API06-005-BE-02
@contract C-API06-05
"""

class StageTimerService:
    """
    @class StageTimerService
    @story US-API06-005
    @subtask ST-API06-005-BE-02
    @contract C-API06-05
    In plain words: Stage timings in each recognition reply.
    @dependencies MetricsService.observe_stage, StageTimingsSchema
    Class RTM: US-API06-005 | ST-API06-005-BE-02 | C-API06-05
    """

    def time(self):
        """
        @method StageTimerService.time
        @story US-API06-005
        """
        # TODO: step 1: A context manager: start a timer for a `StageName`, stop it on exit, even when the stage raises. (uses `MetricsService.observe_stage`)
        # TODO: step 2: Send the value to `MetricsService.observe_stage` and keep it for `snapshot`. (uses `MetricsService.observe_stage`)
        raise NotImplementedError

    def snapshot(self):
        """
        @method StageTimerService.snapshot
        @story US-API06-005
        """
        # TODO: step 1: Return the stage names with milliseconds and the total, as `StageTimingsSchema` (verify, identify and liveness replies; suggested names: decode, gate, liveness, embed, match, decide). (uses `StageTimingsSchema`)
        raise NotImplementedError

