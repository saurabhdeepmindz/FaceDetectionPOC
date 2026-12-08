"""
@file     libs/telemetry/services/evaluation_service.py
@module   Session and credentials
@description
  verify_digest [security].
  In plain words: verify_digest [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/services/evaluation_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-003
@subtask  ST-TEN10-003-BE-04
@contract C-TEN10-02
"""

class EvaluationService:
    """
    @class EvaluationService
    @story US-TEN10-003
    @subtask ST-TEN10-003-BE-04
    @contract C-TEN10-02
    @owasp A01 AC-SEC-TEN-17-01
    In plain words: verify_digest [security].
    @dependencies ChosenThresholdPort.chosen_threshold, EvaluationIntegrityException, EvaluationPointRepository.for_run, EvaluationResultRepository.for_run, EvaluationRunRepository.get_in_tenant, IstDayService.today, KpiViewService.strip, RunNotFoundException
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-04 | C-TEN10-02 | A01 AC-SEC-TEN-17-01
    """

    def latest_run(self):
        """
        @method EvaluationService.latest_run
        @story US-TEN10-003
        """
        # TODO: A run id of another tenant answers like an unknown id and is recorded
        raise NotImplementedError

    def list_runs(self):
        """
        @method EvaluationService.list_runs
        @story US-TEN10-003
        """
        # TODO: A run id of another tenant answers like an unknown id and is recorded
        raise NotImplementedError

    def get_run_detail(self):
        """
        @method EvaluationService.get_run_detail
        @story US-TEN10-003
        """
        # TODO: step 1: Read the runs of the tenant newest first; take the chosen run id if it is the tenant's, else the latest. A run id of another tenant answers like an unknown id. (uses `EvaluationRunRepository.get_in_tenant`, `RunNotFoundException`)
        # TODO: step 2: Read results and curve points of the run. (uses `EvaluationResultRepository.for_run`, `EvaluationPointRepository.for_run`)
        # TODO: step 3: Check the stored digest of the run against its results; a mismatch refuses the figures and is logged. (uses `EvaluationService.verify_digest`, `EvaluationIntegrityException`)
        # TODO: step 4: Age: older than 90 days by the shared IST day rule (the 90th day is not yet old); the figures of the old run are still returned. (uses `EvaluationService.older_than_90_days`, `IstDayService.today`)
        # TODO: step 5: Read the strictness in force as `chosen_threshold` (0.42 by default); mark runs made before a model change. (uses `ChosenThresholdPort.chosen_threshold`)
        # TODO: step 6: Label every figure live or measured, with the run date and size for a measured one. (uses `KpiViewService.strip`)
        raise NotImplementedError

    def older_than_90_days(self):
        """
        @method EvaluationService.older_than_90_days
        @story US-TEN10-003
        """
        # TODO: A run id of another tenant answers like an unknown id and is recorded
        raise NotImplementedError

