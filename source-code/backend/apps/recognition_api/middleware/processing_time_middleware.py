"""
@file     apps/recognition_api/middleware/processing_time_middleware.py
@module   Device API: recognition
@description
  Puts the server time of the call on every reply.
  In plain words: header X-Processing-Time-Ms is the time from the start of the request to the first byte of the reply.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/middleware/processing_time_middleware.py
@lld-synced v0.1
@status   built
@story    US-API02-007
@subtask  ST-API02-007-BE-01
@contract C-API02-01, C-API02-02
"""
import time

HEADER = b"x-processing-time-ms"


class ProcessingTimeMiddleware:
    """
    @class ProcessingTimeMiddleware
    @story US-API02-007
    @subtask ST-API02-007-BE-01
    @contract C-API02-01, C-API02-02
    In plain words: adds `X-Processing-Time-Ms` (milliseconds with one decimal) to every HTTP reply, refusals included; the caller's own value of that header is never trusted.
    @dependencies none
    Class RTM: US-API02-007 | ST-API02-007-BE-01 | C-API02-01, C-API02-02
    """

    def __init__(self, app, clock=time.perf_counter) -> None:
        self.app, self._clock = app, clock

    async def __call__(self, scope, receive, send) -> None:
        """
        @method ProcessingTimeMiddleware.__call__
        @story US-API02-007
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        started = self._clock()

        async def send_timed(message) -> None:
            if message["type"] == "http.response.start":
                elapsed = f"{(self._clock() - started) * 1000:.1f}".encode("ascii")
                headers = [h for h in message.get("headers", []) if h[0].lower() != HEADER]
                headers.append((HEADER, elapsed))
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, send_timed)
