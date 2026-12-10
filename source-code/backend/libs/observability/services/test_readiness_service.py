"""
@file     libs/observability/services/test_readiness_service.py
@module   Operations
@description  Readiness: all checks pass is ready; a failing, raising or hanging check is not ready; no checks is not ready; the answer is kept 5 seconds; no reason is given.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-03
"""
import asyncio

from libs.observability import ReadinessService


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


async def good() -> None:
    return None


async def bad() -> None:
    raise RuntimeError("password=secret host=db.internal")


async def hangs() -> None:
    await asyncio.sleep(30)


def run(service):
    return asyncio.run(service.check())


class TestReadinessService:
    def test_all_good_is_ready(self):
        """@tc TC-API06-002-P30"""
        result = run(ReadinessService({"database": good, "cache": good}))
        assert result.ready and result.as_body() == {"status": "ready", "checks": {"cache": "ok", "database": "ok"}}

    def test_a_raising_check_is_not_ready_and_gives_no_reason(self):
        """@tc TC-API06-002-S30"""
        result = run(ReadinessService({"database": bad, "cache": good}))
        assert not result.ready and result.checks == {"cache": "ok", "database": "failed"}
        assert "secret" not in str(result.as_body()) and "db.internal" not in str(result.as_body())

    def test_a_hanging_check_is_not_ready(self):
        """@tc TC-API06-002-S31"""
        assert not run(ReadinessService({"database": hangs}, timeout=0.05)).ready

    def test_no_checks_is_not_ready(self):
        """@tc TC-API06-002-S32"""
        assert not run(ReadinessService({})).ready

    def test_the_answer_is_kept_five_seconds(self):
        """@tc TC-API06-002-P31"""
        clock, calls = Clock(), []

        async def counted() -> None:
            calls.append(1)

        service = ReadinessService({"database": counted}, clock=clock)
        run(service)
        clock.now = 4.9
        run(service)
        assert len(calls) == 1
        clock.now = 5.1
        run(service)
        assert len(calls) == 2
