"""
@file     libs/telemetry/policies/telemetry_query_policy.py
@module   Access control
@description
  check_run_id [security].
  In plain words: check_run_id [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/policies/telemetry_query_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-08
@contract C-TEN10-01
"""

class TelemetryQueryPolicy:
    """
    @class TelemetryQueryPolicy
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-08
    @contract C-TEN10-01
    @owasp A03 AC-SEC-TEN-17-06
    In plain words: check_run_id [security].
    @dependencies none
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-08 | C-TEN10-01 | A03 AC-SEC-TEN-17-06
    """

    def check_period(self):
        """
        @method TelemetryQueryPolicy.check_period
        @story US-TEN10-001
        """
        # TODO: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field
        raise NotImplementedError

    def check_metric(self):
        """
        @method TelemetryQueryPolicy.check_metric
        @story US-TEN10-001
        """
        # TODO: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field
        raise NotImplementedError

    def check_gate(self):
        """
        @method TelemetryQueryPolicy.check_gate
        @story US-TEN10-001
        """
        # TODO: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field
        raise NotImplementedError

    def check_step(self):
        """
        @method TelemetryQueryPolicy.check_step
        @story US-TEN10-001
        """
        # TODO: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field
        raise NotImplementedError

    def check_format(self):
        """
        @method TelemetryQueryPolicy.check_format
        @story US-TEN10-001
        """
        # TODO: Period, gate, panel, metric, step, run id and format are checked on the server; the error names the field
        raise NotImplementedError

