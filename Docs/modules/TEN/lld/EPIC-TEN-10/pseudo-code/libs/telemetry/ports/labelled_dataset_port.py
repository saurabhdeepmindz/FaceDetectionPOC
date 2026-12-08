"""
@file     libs/telemetry/ports/labelled_dataset_port.py
@module   Error handling
@description
  Evaluation run is stored as counts only by the evaluation command.
  In plain words: Evaluation run is stored as counts only by the evaluation command. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/ports/labelled_dataset_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-05
"""

class LabelledDatasetPort:
    """
    @class LabelledDatasetPort
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-05
    In plain words: Evaluation run is stored as counts only by the evaluation command.
    @dependencies none
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-05 | no contract
    """

    def read_trials(self):
        """
        @method LabelledDatasetPort.read_trials
        @story US-TEN10-006
        """
        # TODO: steps of LabelledDatasetPort.read_trials as the LLD slice describes them
        raise NotImplementedError

    def describe(self):
        """
        @method LabelledDatasetPort.describe
        @story US-TEN10-006
        """
        # TODO: steps of LabelledDatasetPort.describe as the LLD slice describes them
        raise NotImplementedError

