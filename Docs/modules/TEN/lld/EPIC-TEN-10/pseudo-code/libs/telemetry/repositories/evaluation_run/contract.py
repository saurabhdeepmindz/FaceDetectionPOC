"""
@file     libs/telemetry/repositories/evaluation_run/contract.py
@module   Session and credentials
@description
  Evaluation runs, curves and the age of the latest run.
  In plain words: Evaluation runs, curves and the age of the latest run. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/repositories/evaluation_run/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-003
@subtask  ST-TEN10-003-BE-07
@contract C-TEN10-02
"""

class EvaluationRunRepository:
    """
    @class EvaluationRunRepository
    @story US-TEN10-003
    @subtask ST-TEN10-003-BE-07
    @contract C-TEN10-02
    In plain words: Evaluation runs, curves and the age of the latest run.
    @dependencies none
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-07 | C-TEN10-02
    """

    def list_runs(self):
        """
        @method EvaluationRunRepository.list_runs
        @story US-TEN10-003
        """
        # TODO: steps of EvaluationRunRepository.list_runs as the LLD slice describes them
        raise NotImplementedError

    def get_in_tenant(self):
        """
        @method EvaluationRunRepository.get_in_tenant
        @story US-TEN10-003
        """
        # TODO: steps of EvaluationRunRepository.get_in_tenant as the LLD slice describes them
        raise NotImplementedError

    def add_run(self):
        """
        @method EvaluationRunRepository.add_run
        @story US-TEN10-003
        """
        # TODO: steps of EvaluationRunRepository.add_run as the LLD slice describes them
        raise NotImplementedError

