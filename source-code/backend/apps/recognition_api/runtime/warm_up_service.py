"""
@file     apps/recognition_api/runtime/warm_up_service.py
@module   Platform runtime
@description
  Loads the real models once when the service starts.
  In plain words: the face models are big and load on first use (about 7 seconds); this loads and runs each once in the background after the start, so the first real check is as fast as the next; the service says "ready" only when it is done; a failure keeps it not ready and is logged by name only.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none (R87)
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-06
@contract C-API06-02
"""
import logging
import time
from collections.abc import Callable

log = logging.getLogger("fdapi.warm_up")


class WarmUpService:
    """
    @class WarmUpService
    @story US-API06-002
    @subtask ST-API06-002-BE-06
    In plain words: `run()` calls each named step once; `state` is `pending`, `ready` or `failed`; `done` is true only for `ready`. A step that raises makes the state `failed` (the other steps still run so the log names every failure).
    @dependencies none
    Class RTM: US-API06-002 | ST-API06-002-BE-06 | C-API06-02 | no owasp
    """

    def __init__(self, steps: dict[str, Callable[[], None]]) -> None:
        self._steps = dict(steps)
        self.state = "pending" if steps else "ready"
        self.seconds: float | None = None

    @property
    def done(self) -> bool:
        return self.state == "ready"

    def run(self) -> None:
        started, failed = time.monotonic(), []
        for name, step in self._steps.items():
            try:
                step()
            except Exception:  # noqa: BLE001 - a failed model load keeps the service not ready; only the name is logged
                failed.append(name)
        self.seconds = round(time.monotonic() - started, 1)
        self.state = "failed" if failed else "ready"
        if failed:
            log.error("warm-up failed for: %s", ", ".join(failed))
        else:
            log.info("warm-up done in %s s", self.seconds)
