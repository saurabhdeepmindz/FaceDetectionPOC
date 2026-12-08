"""
@file     libs/database/services/test_idempotency_service.py
@module   Input handling
@description
  Unit tests of the idempotency service.
  In plain words: first run, repeat, changed body, still running, failure, expiry and tenants are each checked.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/test_idempotency_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-01
@owasp   A04 AC-SEC-PLT-20
"""
import asyncio
import hashlib
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import ConflictException, FakeClock, InvalidRequestException, TenantScope
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.database.services.idempotency_service import PLATFORM_NAMESPACE, IdempotencyService

A, B = "11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222"
KEY = "key-0001-abcdef"
H1, H2 = hashlib.sha256(b"one").hexdigest(), hashlib.sha256(b"two").hexdigest()
START = datetime(2026, 6, 1, 10, 0, tzinfo=UTC)


def _kit():
    repo, clock = InMemoryIdempotencyRepository(), FakeClock(START)
    return IdempotencyService(repo, clock), repo, clock


def _scope(tenant=A):
    return TenantScope.for_tenant(tenant, "actor-1")


def _run(coro):
    return asyncio.run(coro)


class TestIdempotencyService:
    """
    @class TestIdempotencyService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-01
    @owasp A04 AC-SEC-PLT-20
    In plain words: the unit tests of this piece (the security case TC-SEC01-010-S01 is in tests/security/test_idempotency.py).
    """

    def test_the_first_request_runs_and_its_result_is_kept(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, repo, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            assert first.first and first.response is None
            assert await service.complete(first.record, {"id": "t-1"}) is True
            return first, repo
        _first, repo = _run(go())
        assert repo.rows[(uuid.UUID(A), KEY)].status == "done"

    def test_a_repeat_with_the_same_body_gets_the_first_result_and_runs_nothing(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            await service.complete(first.record, {"id": "t-1"})
            return await service.begin(_scope(), KEY, H1)
        again = _run(go())
        assert not again.first and again.response == {"id": "t-1"}

    def test_the_same_key_with_another_body_is_a_conflict(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            await service.complete(first.record, {"id": "t-1"})
            await service.begin(_scope(), KEY, H2)
        with pytest.raises(ConflictException):
            _run(go())

    def test_a_repeat_while_the_first_is_still_running_is_a_conflict(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            await service.begin(_scope(), KEY, H1)
            await service.begin(_scope(), KEY, H1)
        with pytest.raises(ConflictException):
            _run(go())

    def test_a_failed_run_frees_the_key_so_a_retry_runs(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            assert await service.fail(first.record) is True
            return await service.begin(_scope(), KEY, H1)
        assert _run(go()).first

    def test_a_finished_key_is_not_freed_by_fail(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            await service.complete(first.record, {"id": 1})
            assert await service.fail(first.record) is False
            return await service.begin(_scope(), KEY, H1)
        assert _run(go()).response == {"id": 1}

    def test_two_tenants_with_the_same_key_do_not_meet(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _, _ = _kit()
            a = await service.begin(_scope(A), KEY, H1)
            b = await service.begin(_scope(B), KEY, H1)
            return a, b
        a, b = _run(go())
        assert a.first and b.first and a.record.tenant_id != b.record.tenant_id

    def test_platform_actions_keep_their_keys_in_the_platform_namespace(self):
        """
        @tc -
        @story US-SEC01-010
        """
        outcome = _run(_kit()[0].begin(TenantScope.platform_wide("p-1"), KEY, H1))
        assert outcome.record.tenant_id == PLATFORM_NAMESPACE

    def test_a_key_expires_after_24_hours(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, _repo, clock = _kit()
            first = await service.begin(_scope(), KEY, H1)
            await service.complete(first.record, {"id": 1})
            clock.advance(hours=23)
            assert not (await service.begin(_scope(), KEY, H1)).first
            clock.advance(hours=2)
            return await service.begin(_scope(), KEY, H2)
        assert _run(go()).first

    def test_purge_removes_only_expired_keys(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go():
            service, repo, clock = _kit()
            await service.begin(_scope(), KEY, H1)
            clock.advance(hours=12)
            await service.begin(_scope(), "key-0002-abcdef", H1)
            clock.advance(hours=13)
            return await service.purge(), repo
        removed, repo = _run(go())
        assert removed == 1 and len(repo.rows) == 1

    @pytest.mark.parametrize("key", ["", "short", "x" * 256, "has space 123456", "line\nbreak-1234", None, 5, "semi;colon-1234"])
    def test_a_bad_key_is_refused_without_echo(self, key):
        """
        @tc -
        @story US-SEC01-010
        """
        with pytest.raises(InvalidRequestException) as caught:
            _run(_kit()[0].begin(_scope(), key, H1))
        assert str(key) not in str(caught.value.issues) or key in ("", None, 5)

    @pytest.mark.parametrize("bad", ["", "abc", "Z" * 64, "A" * 64, None])
    def test_a_bad_request_hash_is_refused(self, bad):
        """
        @tc -
        @story US-SEC01-010
        """
        with pytest.raises(ValueError):
            _run(_kit()[0].begin(_scope(), KEY, bad))

    def test_a_scope_is_required(self):
        """
        @tc -
        @story US-SEC01-010
        """
        with pytest.raises(ValueError):
            _run(_kit()[0].begin("tenant", KEY, H1))  # type: ignore[arg-type]

    def test_only_a_json_object_up_to_64_kib_is_kept(self):
        """
        @tc -
        @story US-SEC01-010
        """
        async def go(response):
            service, _, _ = _kit()
            first = await service.begin(_scope(), KEY, H1)
            return await service.complete(first.record, response)
        for bad in (["list"], "text", None, {"x": "y" * 70000}):
            with pytest.raises(ValueError):
                _run(go(bad))
        assert _run(go({})) is True

    def test_a_row_that_vanishes_between_the_two_calls_is_taken_again(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: another worker purged the row after our insert was refused; we try the insert again.
        """
        class Racing(InMemoryIdempotencyRepository):
            async def get(self, tenant_id, key):
                self.rows.pop((tenant_id, key), None)

        async def go():
            repo = Racing()
            service = IdempotencyService(repo, FakeClock(START))
            await repo.insert_if_absent(uuid.UUID(A), KEY, H1, START.replace(year=2027))
            return await service.begin(_scope(), KEY, H1)
        assert _run(go()).first
