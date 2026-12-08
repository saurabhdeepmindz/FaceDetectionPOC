"""
@file     libs/telemetry/services/evaluation_recorder_service.py
@module   Error handling
@description
  EvaluationRecorderService store_run(run, results, points) (one transaction, insert only, writes the digest) [security].
  In plain words: EvaluationRecorderService store_run(run, results, points) (one transaction, insert only, writes the digest) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/services/evaluation_recorder_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-08
"""

class EvaluationRecorderService:
    """
    @class EvaluationRecorderService
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-08
    @owasp A08 AC-SEC-TEN-17-12
    In plain words: EvaluationRecorderService store_run(run, results, points) (one transaction, insert only, writes the digest) [security].
    @dependencies none
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-08 | no contract | A08 AC-SEC-TEN-17-12
    """

    def run(self):
        """
        @method EvaluationRecorderService.run
        @story US-TEN10-006
        """
        # TODO: Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest
        raise NotImplementedError

