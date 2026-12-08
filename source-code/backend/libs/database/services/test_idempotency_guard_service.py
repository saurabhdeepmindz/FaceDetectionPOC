"""
@file     libs/database/services/test_idempotency_guard_service.py
@module   Input handling
@description
  Tests of IdempotencyGuard.
  In plain words: one key, one effect; a failed run frees the key.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-10
"""
import asyncio
from datetime import UTC, datetime

import pytest

from libs.common import ConflictException, FakeClock, TenantScope
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.database.services.idempotency_guard_service import IdempotencyGuard
from libs.database.services.idempotency_service import IdempotencyService

KEY = "create-tenant-0001"
SCOPE = TenantScope.platform_wide("actor-1")


def guard():
    return IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), FakeClock(datetime(2026, 6, 1, tzinfo=UTC))))


class Counter:
    def __init__(self):
        self.runs = 0

    async def __call__(self):
        self.runs += 1
        return {"n": self.runs}


class TestIdempotencyGuard:
    def test_the_second_call_gets_the_first_answer_and_runs_nothing(self):
        """@tc TC-PLT01-002-P04"""
        g, act = guard(), Counter()
        first = asyncio.run(g.run_once(SCOPE, KEY, {"a": 1, "b": 2}, act))
        again = asyncio.run(g.run_once(SCOPE, KEY, {"b": 2, "a": 1}, act))
        assert first == ({"n": 1}, False) and again == ({"n": 1}, True) and act.runs == 1

    def test_another_body_with_the_same_key_is_a_conflict(self):
        """@tc TC-PLT01-002-P04"""
        g, act = guard(), Counter()
        asyncio.run(g.run_once(SCOPE, KEY, {"a": 1}, act))
        with pytest.raises(ConflictException):
            asyncio.run(g.run_once(SCOPE, KEY, {"a": 2}, act))
        assert act.runs == 1

    def test_a_failed_action_frees_the_key(self):
        """@tc TC-PLT01-002-P01"""
        g = guard()

        async def boom():
            raise RuntimeError("down")

        with pytest.raises(RuntimeError):
            asyncio.run(g.run_once(SCOPE, KEY, {"a": 1}, boom))
        assert asyncio.run(g.run_once(SCOPE, KEY, {"a": 1}, Counter())) == ({"n": 1}, False)

    def test_a_bad_key_is_refused(self):
        """@tc TC-PLT01-002-P02"""
        from libs.common import InvalidRequestException
        with pytest.raises(InvalidRequestException):
            asyncio.run(guard().run_once(SCOPE, "x", {}, Counter()))
