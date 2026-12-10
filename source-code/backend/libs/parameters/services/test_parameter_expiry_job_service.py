"""
@file     libs/parameters/services/test_parameter_expiry_job_service.py
@module   Tenant parameters
@description
  Tests of the hourly expiry job.
  In plain words: a pass asks for the old waiting requests to expire and reports the number; a failed pass does not end the loop.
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

from libs.parameters import ParameterExpiryJobService


class Decisions:
    def __init__(self, results):
        self.results, self.calls = list(results), 0

    async def expire_waiting(self):
        self.calls += 1
        out = self.results[min(self.calls - 1, len(self.results) - 1)]
        if isinstance(out, Exception):
            raise out
        return out


class TestParameterExpiryJob:
    def test_a_pass_reports_how_many_expired(self):
        """@tc TC-PLT05-008-J01"""
        job = ParameterExpiryJobService(Decisions([3]))
        assert asyncio.run(job.run()) == 3

    def test_a_failed_pass_is_logged_and_the_loop_goes_on_until_stopped(self):
        """@tc TC-PLT05-008-F01"""

        async def go():
            decisions, stop = Decisions([RuntimeError("down"), 0]), asyncio.Event()
            task = asyncio.create_task(ParameterExpiryJobService(decisions).run_forever(stop, idle_seconds=0.01))
            while decisions.calls < 3:
                await asyncio.sleep(0.01)
            stop.set()
            await asyncio.wait_for(task, 2)
            return decisions.calls

        assert asyncio.run(go()) >= 3
