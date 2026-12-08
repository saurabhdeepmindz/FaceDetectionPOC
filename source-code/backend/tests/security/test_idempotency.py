"""
@file     tests/security/test_idempotency.py
@module   Input handling
@description
  Security test of repeated actions: a second request with the same key has no second effect.
  In plain words: send the same create request twice, many times and at the same time, and see one effect.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_idempotency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-06
@owasp   A04 AC-SEC-PLT-20
"""
import asyncio
from datetime import UTC, datetime

import httpx
import pytest
from fastapi import FastAPI, Request

from apps.admin_api.dependencies.idempotency_dependency import IdempotencyDependency
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from libs.common import FakeClock, TenantScope
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.database.services.idempotency_service import IdempotencyService

A, B = "11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222"
START = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


class Kit:
    """An app with one changing route (create) that does one visible effect each time it really runs."""

    def __init__(self, tenant: str = A, delay: float = 0.0, fail_first: bool = False) -> None:
        self.effects: list[str] = []
        self.clock = FakeClock(START)
        self.service = IdempotencyService(InMemoryIdempotencyRepository(), self.clock)
        self.tenant, self.delay, self.fail_first = tenant, delay, fail_first
        dependency = IdempotencyDependency(self.service)
        app = FastAPI()
        ErrorPresenter.register(app)
        kit = self

        @app.post("/tenants")
        async def create(request: Request) -> dict:
            outcome = await dependency(request, TenantScope.for_tenant(kit.tenant, "actor-1"))
            if outcome is not None and not outcome.first:
                return outcome.response
            try:
                await asyncio.sleep(kit.delay)
                if kit.fail_first and not kit.effects and not getattr(kit, "failed", False):
                    kit.failed = True
                    raise RuntimeError("forced failure")
                kit.effects.append((await request.body()).decode())
                response = {"id": f"tenant-{len(kit.effects)}"}
                if outcome is not None:
                    await kit.service.complete(outcome.record, response)
                return response
            except Exception:
                if outcome is not None:
                    await kit.service.fail(outcome.record)
                raise

        @app.get("/tenants")
        async def read(request: Request) -> dict:
            await dependency(request, TenantScope.for_tenant(kit.tenant, "actor-1"))
            return {"count": len(kit.effects)}

        self.client = httpx.AsyncClient(transport=httpx.ASGITransport(app=app, raise_app_exceptions=False), base_url="http://t")

    def post(self, key: str | None = "key-0001-abcdef", body: str = '{"name":"Acme"}'):
        headers = {"Idempotency-Key": key} if key else {}
        return self.client.post("/tenants", content=body, headers={"content-type": "application/json", **headers})


def run(coro):
    return asyncio.run(coro)


class TestIdempotency:
    """
    @class TestIdempotency
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-06
    @owasp A04 AC-SEC-PLT-20
    In plain words: double click, retry and replay of a changing request.
    """

    @pytest.mark.security
    def test_second_request_has_no_second_effect(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        In plain words: the same request sent again (and again) with the same key runs once; every answer is the first
        answer; the same key with another body is a 409 and runs nothing; a new key is a new action.
        """
        async def go():
            kit = Kit()
            first = await kit.post()
            repeats = [await kit.post() for _ in range(5)]
            changed = await kit.post(body='{"name":"Other"}')
            other_key = await kit.post(key="key-0002-abcdef")
            return kit, first, repeats, changed, other_key
        kit, first, repeats, changed, other_key = run(go())
        assert first.status_code == 200 and first.json() == {"id": "tenant-1"}
        assert all(r.status_code == 200 and r.json() == first.json() for r in repeats)
        assert changed.status_code == 409 and changed.json()["error"]["code"] == "CONFLICT"
        assert other_key.json() == {"id": "tenant-2"}
        assert kit.effects == ['{"name":"Acme"}', '{"name":"Acme"}'] and len(kit.effects) == 2  # one for each key

    @pytest.mark.security
    def test_a_burst_of_the_same_request_at_the_same_time_has_one_effect(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        In plain words: ten identical requests at once (double click, retry storm): the action runs once; the others
        get the same result or a 409 "still running"; none runs a second time.
        """
        async def go():
            kit = Kit(delay=0.05)
            answers = await asyncio.gather(*[kit.post() for _ in range(10)])
            return kit, answers
        kit, answers = run(go())
        assert len(kit.effects) == 1
        ok = [a for a in answers if a.status_code == 200]
        assert len(ok) >= 1 and all(a.json() == {"id": "tenant-1"} for a in ok)
        assert all(a.status_code in (200, 409) for a in answers)

    @pytest.mark.security
    def test_a_failed_first_run_frees_the_key_and_the_retry_runs(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        """
        async def go():
            kit = Kit(fail_first=True)
            failed = await kit.post()
            retry = await kit.post()
            again = await kit.post()
            return kit, failed, retry, again
        kit, failed, retry, again = run(go())
        assert failed.status_code == 500 and "forced failure" not in failed.text
        assert retry.status_code == 200 and again.json() == retry.json() and len(kit.effects) == 1

    @pytest.mark.security
    def test_a_changing_request_without_a_valid_key_is_refused_and_nothing_runs(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        """
        async def go():
            kit = Kit()
            answers = [await kit.post(key=None)] + [await kit.post(key=k) for k in ("short", "has space 123456", "x" * 300, "semi;colon-12345")]
            return kit, answers
        kit, answers = run(go())
        assert [a.status_code for a in answers] == [400] * 5
        assert all(a.json()["error"]["code"] == "INVALID_REQUEST" for a in answers) and kit.effects == []

    @pytest.mark.security
    def test_a_read_needs_no_key(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        """
        async def go():
            kit = Kit()
            return await kit.client.get("/tenants")
        assert run(go()).json() == {"count": 0}

    @pytest.mark.security
    def test_the_same_key_of_two_tenants_is_two_actions(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        In plain words: one tenant cannot use up or replay the key of another.
        """
        async def go():
            kit = Kit(tenant=A)
            first = await kit.post()
            kit.tenant = B
            second = await kit.post()
            kit.tenant = A
            third = await kit.post()
            return kit, first, second, third
        kit, first, second, third = run(go())
        assert (first.json(), second.json(), third.json()) == ({"id": "tenant-1"}, {"id": "tenant-2"}, {"id": "tenant-1"})
        assert len(kit.effects) == 2

    @pytest.mark.security
    def test_a_key_works_again_after_24_hours(self):
        """
        @tc TC-SEC01-010-S01
        @story US-SEC01-010
        @ac AC-SEC01-010-01
        """
        async def go():
            kit = Kit()
            await kit.post()
            kit.clock.advance(hours=23)
            same = await kit.post()
            kit.clock.advance(hours=2)
            later = await kit.post()
            return kit, same, later
        kit, same, later = run(go())
        assert same.json() == {"id": "tenant-1"} and later.json() == {"id": "tenant-2"} and len(kit.effects) == 2
