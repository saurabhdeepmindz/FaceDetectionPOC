"""
@file     libs/parameters/services/parameter_expiry_job_service.py
@module   Tenant parameters
@description
  ParameterExpiryJobService: the hourly job that expires parameter requests waiting more than 14 days.
  In plain words: every hour it asks the decision service to expire the old waiting requests; a failed pass is logged without details and tried again at the next hour; it never changes a value.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-008
@subtask  ST-PLT05-008-BE-03
@contract C-PLT05-08
@owasp   A04 A09
"""
import asyncio
import contextlib
import logging
from typing import Any

LOG = logging.getLogger(__name__)


class ParameterExpiryJobService:
    """
    @class ParameterExpiryJobService
    @story US-PLT05-008
    @subtask ST-PLT05-008-BE-03
    @contract C-PLT05-08
    @owasp A04 A09
    In plain words: `run` is one pass and returns how many requests expired; `run_forever` repeats it each hour until told to stop.
    @dependencies ParameterDecisionService
    Class RTM: US-PLT05-008 | ST-PLT05-008-BE-03 | C-PLT05-08 | A04 A09
    """

    def __init__(self, decisions: Any) -> None:
        self._decisions = decisions

    async def run(self) -> int:
        return int(await self._decisions.expire_waiting())

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 3600.0) -> None:
        while not stop.is_set():
            try:
                await self.run()
            except Exception:  # noqa: BLE001 - one failed pass must not end the job
                LOG.warning("parameter expiry pass failed")
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(stop.wait(), idle_seconds)
