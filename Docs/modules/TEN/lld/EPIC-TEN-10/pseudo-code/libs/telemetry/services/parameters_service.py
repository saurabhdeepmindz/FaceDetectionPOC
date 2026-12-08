"""
@file     libs/telemetry/services/parameters_service.py
@module   Access control
@description
  Parameter table with the status set on the server.
  In plain words: Parameter table with the status set on the server. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/services/parameters_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-11
@contract C-TEN10-01
"""

class ParametersService:
    """
    @class ParametersService
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-11
    @contract C-TEN10-01
    In plain words: Parameter table with the status set on the server.
    @dependencies EvaluationService.latest_run, EvaluationService.older_than_90_days, LoadRunPort.latest_load_results, ParameterStatusService.status_of, ParameterTargetPolicy.target_for, SpeedMetricsService.live_figures
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-11 | C-TEN10-01
    """

    def get_parameters(self):
        """
        @method ParametersService.get_parameters
        @story US-TEN10-001
        """
        # TODO: step 1: Load the latest evaluation run of the tenant and its results (none: accuracy rows are `not_available`, no status). (uses `EvaluationService.latest_run`)
        # TODO: step 2: Read the live average, p95, busiest-minute throughput and server-error share from the roll-ups for the period and gate. (uses `SpeedMetricsService.live_figures`)
        # TODO: step 3: Read the load-test run for throughput and errors when one exists (TBD-Future EPIC-API-09); none: shown as live only. (uses `LoadRunPort.latest_load_results`)
        # TODO: step 4: Targets from the FR-043 table, with the server class in use for throughput. (uses `ParameterTargetPolicy.target_for`)
        # TODO: step 5: Status by the pure rule: Met inside the target; Close to the limit at 80 percent or more of the allowed value; Not met outside; two-sided targets use the lower end for Met and the upper end as the limit (Suggested, Appendix B point 6). Request values never enter it. (uses `ParameterStatusService.status_of`)
        # TODO: step 6: Build the source line (run date, number of people and trials, speed is live) and the flags `older_than_90_days`, `targets_validated`. (uses `ParametersService._source_line`, `EvaluationService.older_than_90_days`)
        raise NotImplementedError

    def _accuracy_rows(self):
        """
        @method ParametersService._accuracy_rows
        @story US-TEN10-001
        """
        # TODO: steps of ParametersService._accuracy_rows as the LLD slice describes them
        raise NotImplementedError

    def _speed_rows(self):
        """
        @method ParametersService._speed_rows
        @story US-TEN10-001
        """
        # TODO: steps of ParametersService._speed_rows as the LLD slice describes them
        raise NotImplementedError

    def _source_line(self):
        """
        @method ParametersService._source_line
        @story US-TEN10-001
        """
        # TODO: steps of ParametersService._source_line as the LLD slice describes them
        raise NotImplementedError

