"""
@file     libs/telemetry/services/speed_metrics_service.py
@module   Input handling
@description
  Live speed figures: response time, p95, throughput, server errors and time per step.
  In plain words: Live speed figures: response time, p95, throughput, server errors and time per step. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/services/speed_metrics_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-002
@subtask  ST-TEN10-002-BE-01
@contract C-TEN10-03
"""

class SpeedMetricsService:
    """
    @class SpeedMetricsService
    @story US-TEN10-002
    @subtask ST-TEN10-002-BE-01
    @contract C-TEN10-03
    In plain words: Live speed figures: response time, p95, throughput, server errors and time per step.
    @dependencies CheckRollupRepository.speed_rows, SeriesQuerySchema.check_max_points, SeriesQuerySchema.check_metric, TelemetryQueryPolicy.check_step
    Class RTM: US-TEN10-002 | ST-TEN10-002-BE-01 | C-TEN10-03
    """

    def live_figures(self):
        """
        @method SpeedMetricsService.live_figures
        @story US-TEN10-002
        """
        # TODO: steps of SpeedMetricsService.live_figures as the LLD slice describes them
        raise NotImplementedError

    def step_time(self):
        """
        @method SpeedMetricsService.step_time
        @story US-TEN10-002
        """
        # TODO: steps of SpeedMetricsService.step_time as the LLD slice describes them
        raise NotImplementedError

    def series_points(self):
        """
        @method SpeedMetricsService.series_points
        @story US-TEN10-002
        """
        # TODO: step 1: Check metric (on the allow-list), period, step (hour or day) and gate; refuse otherwise naming the field. (uses `SeriesQuerySchema.check_metric`, `TelemetryQueryPolicy.check_step`)
        # TODO: step 2: Read the hourly roll-up rows of the tenant for the period and gate. (uses `CheckRollupRepository.speed_rows`)
        # TODO: step 3: Group to the step; compute the average, the p95 (read to one latency band) or the busiest-minute throughput or the error share. (uses `SpeedMetricsService._p95_from_bands`)
        # TODO: step 4: For `step_time` return the six averages (decode, detect, live-person check, embed, search, record) and their total. (uses `SpeedMetricsService.step_time`)
        # TODO: step 5: Cap the number of points (1,000, Suggested) and return counts and times only. (uses `SeriesQuerySchema.check_max_points`)
        raise NotImplementedError

    def _p95_from_bands(self):
        """
        @method SpeedMetricsService._p95_from_bands
        @story US-TEN10-002
        """
        # TODO: steps of SpeedMetricsService._p95_from_bands as the LLD slice describes them
        raise NotImplementedError

