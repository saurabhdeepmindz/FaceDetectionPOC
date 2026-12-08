"""
@file     libs/telemetry/ports/trial_runner_port.py
@module   Error handling
@description
  run_trial(sample) -> score.
  In plain words: run_trial(sample) -> score. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/ports/trial_runner_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-04
"""

class TrialRunnerPort:
    """
    @class TrialRunnerPort
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-04
    In plain words: run_trial(sample) -> score.
    @dependencies none
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-04 | no contract
    """

    def decision(self):
        """
        @method TrialRunnerPort.decision
        @story US-TEN10-006
        """
        # TODO: steps of TrialRunnerPort.decision as the LLD slice describes them
        raise NotImplementedError

