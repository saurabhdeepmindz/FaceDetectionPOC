"""
@file     libs/observability/services/metrics_service.py
@module   Input handling
@description
  Metrics route in Prometheus format.
  In plain words: Metrics route in Prometheus format. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/observability/services/metrics_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-003
@subtask  ST-API06-003-BE-02
@contract C-API06-03
"""

class MetricsService:
    """
    @class MetricsService
    @story US-API06-003
    @subtask ST-API06-003-BE-02
    @contract C-API06-03
    @owasp A02 AC-SEC-API-06-04
    In plain words: Metrics route in Prometheus format.
    @dependencies StageName
    Class RTM: US-API06-003 | ST-API06-003-BE-02 | C-API06-03 | A02 AC-SEC-API-06-04
    """

    def observe_request(self):
        """
        @method MetricsService.observe_request
        @story US-API06-003
        """
        # TODO: step 1: Count a request by route template (never the raw path), method and status class; count errors by route and code.
        # TODO: step 2: Control (A02, AC-SEC-API-06-04): the label names are a fixed list; a tenant id, key id, employee name or id is never a label or a value.
        raise NotImplementedError

    def observe_stage(self):
        """
        @method MetricsService.observe_stage
        @story US-API06-003
        """
        # TODO: step 1: Record a stage time in the histogram `fdapi_stage_seconds`, label `stage` from `StageName` only (AC-API-06-09). `count_spoof` counts spoof refusals by code. (uses `StageName`)
        raise NotImplementedError

    def count_spoof(self):
        """
        @method MetricsService.count_spoof
        @story US-API06-003
        """
        # TODO: No image, template, key, token, employee name or id appears in metrics, headers or logs
        raise NotImplementedError

    def render(self):
        """
        @method MetricsService.render
        @story US-API06-003
        """
        # TODO: step 1: Render all counters and histograms as Prometheus text; nothing else is added (no host name, no environment detail).
        raise NotImplementedError

