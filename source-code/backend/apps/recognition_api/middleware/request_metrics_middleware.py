"""
@file     apps/recognition_api/middleware/request_metrics_middleware.py
@module   Operations
@description
  Counts every request and its time for the metrics route.
  In plain words: after the answer is sent it records the route template (never the raw path), the method, the status class and the seconds; with no metrics installed it does nothing; it never changes an answer.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-003
@subtask  ST-API06-003-BE-04
@owasp    A01 A02 AC-SEC-API-06-02
"""
import time


class RequestMetricsMiddleware:
    """
    @class RequestMetricsMiddleware
    @story US-API06-003
    @subtask ST-API06-003-BE-04
    In plain words: a failure to record is swallowed; a request is never slowed or failed by the metrics.
    @dependencies MetricsService (app.state.metrics)
    Class RTM: US-API06-003 | ST-API06-003-BE-04 | C-API06-03
    """

    def __init__(self, app, clock=time.perf_counter) -> None:
        self.app, self._clock = app, clock

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        started, status = self._clock(), [500]

        async def send_seen(message) -> None:
            if message["type"] == "http.response.start":
                status[0] = int(message["status"])
            await send(message)

        try:
            await self.app(scope, receive, send_seen)
        finally:
            metrics = getattr(getattr(scope.get("app"), "state", None), "metrics", None)
            if metrics is not None:
                route = scope.get("route")
                try:
                    metrics.observe_request(getattr(route, "path", None), scope.get("method", "GET"), status[0], self._clock() - started)
                except Exception:  # noqa: BLE001  # nosec B110
                    pass
