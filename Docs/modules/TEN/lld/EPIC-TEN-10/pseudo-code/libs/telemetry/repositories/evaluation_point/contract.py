"""
@file     libs/telemetry/repositories/evaluation_point/contract.py
@module   Session and credentials
@description
  Evaluation runs, curves and the age of the latest run.
  In plain words: Evaluation runs, curves and the age of the latest run. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/repositories/evaluation_point/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-003
@subtask  ST-TEN10-003-BE-11
@contract C-TEN10-02
"""

class EvaluationPointRepository:
    """
    @class EvaluationPointRepository
    @story US-TEN10-003
    @subtask ST-TEN10-003-BE-11
    @contract C-TEN10-02
    In plain words: Evaluation runs, curves and the age of the latest run.
    @dependencies none
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-11 | C-TEN10-02
    """

    def for_run(self):
        """
        @method EvaluationPointRepository.for_run
        @story US-TEN10-003
        """
        # TODO: steps of EvaluationPointRepository.for_run as the LLD slice describes them
        raise NotImplementedError

    def add_points(self):
        """
        @method EvaluationPointRepository.add_points
        @story US-TEN10-003
        """
        # TODO: steps of EvaluationPointRepository.add_points as the LLD slice describes them
        raise NotImplementedError

