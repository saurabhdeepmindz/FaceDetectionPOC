"""
@file     tests/api/test_challenge_route.py
@module   Device API: live person
@description
  Tests of POST /v1/sessions/challenge.
  In plain words: guard, tenant from the key, reply shape, no-store, rate limit, log row, fail closed, flash option.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/tests/api/test_challenge_route.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-02
@contract C-API03-02
"""

from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import FakeClock, Principal, UnauthorizedException
from libs.liveness import ChallengeService
from libs.pipeline import CallRecordService
from tests.security.helpers.memory_challenge_store import MemoryChallengeStore
from tests.security.helpers.memory_enrollment_kit import MemoryLog

KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"challenge"}))


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Counter:
    def __init__(self, allowed=True) -> None:
        self.allowed, self.hits = allowed, 0

    async def hit(self, bucket, limit, window):
        self.hits += 1
        return SimpleNamespace(allowed=self.allowed, remaining=5, retry_after=30)


def client(service=True, guard=True, limiter=True, records=True, allowed=True, log=None):
    app = create_app()
    clock = FakeClock()
    counter = Counter(allowed)
    if guard:
        app.state.challenge_guard = Guard()
    if service:
        app.state.challenges = ChallengeService(MemoryChallengeStore(clock), clock)
    if limiter:
        app.state.rate_limiter = RateLimitDependency(counter, SecuritySettings(environment="test"))
    if records:
        app.state.call_records = CallRecordService(log or MemoryLog())
    return TestClient(app, base_url="https://testserver"), counter, app


def ask(c, url="/v1/sessions/challenge", key="good"):
    return c.post(url, headers={"X-API-Key": key})


class TestChallengeRoute:
    """
    @class TestChallengeRoute
    @story US-API03-006
    @subtask ST-API03-006-BE-02
    In plain words: the tests of the challenge route.
    """

    def test_reply_shape_and_no_store(self):
        """
        @tc TC-API03-006-J01
        @story US-API03-006
        """
        c, _, app = client()
        r = ask(c)
        body = r.json()
        assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store" and body["error"] is None
        assert set(body["data"]) == {"challenge_id", "expires_at", "flash_sequence"} and body["data"]["flash_sequence"] is None
        assert "tenant" not in r.text and app.state.challenges.accepts("tenant-a", body["data"]["challenge_id"])

    def test_flash_sequence_on_request(self):
        """
        @tc TC-API03-006-C02
        @story US-API03-006
        """
        c, _, _ = client()
        assert len(ask(c, "/v1/sessions/challenge?flash=true").json()["data"]["flash_sequence"]) == 4

    def test_each_call_gives_a_new_challenge_bound_to_the_key_tenant(self):
        """
        @tc TC-API03-006-P01
        @story US-API03-006
        @owasp A01 AC-SEC-API-03-14
        """
        c, _, app = client()
        a, b = ask(c).json()["data"]["challenge_id"], ask(c).json()["data"]["challenge_id"]
        assert a != b and app.state.challenges.accepts("tenant-b", a) is False

    def test_no_key_is_401_and_a_missing_part_is_503(self):
        """
        @tc TC-API03-006-S01
        @story US-API03-006
        """
        c, _, _ = client()
        assert ask(c, key="bad").status_code == 401
        for missing in ({"guard": False}, {"service": False}, {"limiter": False}, {"records": False}):
            assert ask(client(**missing)[0]).status_code == 503

    def test_a_flood_is_counted_and_refused_429(self):
        """
        @tc TC-API03-006-S02
        @story US-API03-006
        @owasp A04 AC-SEC-API-03-19
        """
        c, counter, _app = client()
        ok = ask(c)
        assert ok.status_code == 200 and ok.headers["X-RateLimit-Remaining"] == "5" and counter.hits == 1
        c2, _, _app2 = client(allowed=False)
        r = ask(c2)
        assert r.status_code == 429 and r.headers["Retry-After"] == "30"
        assert "challenge_id" not in r.text

    def test_one_log_row_per_call_without_secrets(self):
        """
        @tc TC-API03-008-J01
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-10
        """
        log = MemoryLog()
        c, _, _ = client(log=log)
        cid = ask(c).json()["data"]["challenge_id"]
        row = log.rows[0]
        assert len(log.rows) == 1 and (row.call, row.outcome, row.tenant_id, row.key_prefix) == ("challenge", "success", "tenant-a", "fdk_abc")
        assert cid not in repr(row)
