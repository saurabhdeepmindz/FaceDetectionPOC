"""
@file     apps/control_panel/commands/evaluate_command.py
@module   Error handling
@description
  _cleanup [security].
  In plain words: _cleanup [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/apps/control_panel/commands/evaluate_command.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-01
"""

class EvaluateCommand:
    """
    @class EvaluateCommand
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-01
    @owasp A02 AC-SEC-TEN-17-11
    @owasp A09 AC-SEC-TEN-17-13
    In plain words: _cleanup [security].
    @dependencies AuditService.record, EvaluationRecorderService.store_run, EvaluationScoringService.curve_points, EvaluationScoringService.score, LabelledDatasetPort.describe, PipelineTrialRunner.run_trial, TrialRunnerPort.run_trial
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-01 | no contract | A02 AC-SEC-TEN-17-11; A09 AC-SEC-TEN-17-13
    """

    def run(self):
        """
        @method EvaluateCommand.run
        @story US-TEN10-006
        """
        # TODO: step 1: Read the data set and the model versions; write the start audit entry (who started it, when, data set, model versions). (uses `LabelledDatasetPort.describe`, `AuditService.record`)
        # TODO: step 2: Run every labelled trial through the pipeline. (uses `TrialRunnerPort.run_trial`, `PipelineTrialRunner.run_trial`)
        # TODO: step 3: Count wrong acceptances, wrong rejections, accepted attacks and refused live people at the chosen threshold; sweep thresholds and live-person scores for the two curves. (uses `EvaluationScoringService.score`, `EvaluationScoringService.curve_points`)
        # TODO: step 4: Open a transaction; insert the run, the results and the points with their digest; commit or roll back (no partial run). (uses `EvaluationRecorderService.store_run`)
        # TODO: step 5: Delete the pictures and templates of the run; only counts, rates and points stay. (uses `EvaluateCommand._cleanup`)
        raise NotImplementedError

    def _score(self):
        """
        @method EvaluateCommand._score
        @story US-TEN10-006
        """
        # TODO: No test picture and no template made from it stays in the tenant's data after a run
        raise NotImplementedError

    def _store(self):
        """
        @method EvaluateCommand._store
        @story US-TEN10-006
        """
        # TODO: No test picture and no template made from it stays in the tenant's data after a run
        raise NotImplementedError

