"""
@file     tests/api/test_tenant_limits_on_device_api.py
@module   Device API
@description
  Tests of what the saved tenant limits do on the device API.
  In plain words: the key's limit is the tenant's saved limit and shows in the headers; a saved change is in force on the next call; the allowance refuses a check only when switched on; a capability that is off is refused 403 whatever the body says.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005, US-PLT02-006, US-PLT02-007
@subtask  ST-PLT02-005-BE-04
@contract C-PLT02-03
"""
from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import Principal, UnauthorizedException
from libs.tenants import AllowanceService, EffectiveLimits, EffectiveLimitService, FeatureCheckService
from tests.api.test_verify_identify_contract import VERIFY
from tests.security.helpers.memory_rate_limiter import tenant_gate

VERIFY_BODY = {"external_user_id": "E-100", "group_id": "site-1", "frames": ["QUJD", "REVG"]}
LIVE_BODY = {"frames": ["QUJD", "REVG"]}
KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"verify", "liveness"}))
SEEN = {"is_live": True, "tier": "burst", "score": 0.91, "reason": None, "gate": {}, "pass_code": "LIVE_MULTI_FRAME_VERIFIED", "weaker_tier": False, "signals": {}}


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Counter:
    """Counts per bucket like the real limiter; remembers the limit it was asked for."""

    def __init__(self):
        self.hits, self.limits = {}, []

    def hit(self, bucket, limit, window):
        self.limits.append(limit)
        self.hits[bucket] = self.hits.get(bucket, 0) + 1
        n = self.hits[bucket]
        return SimpleNamespace(allowed=n <= limit, remaining=max(0, limit - n), retry_after=30)


class Reader:
    def __init__(self, limits, used=0, fail=False):
        self.limits, self.used, self.fail = limits, used, fail

    async def describe(self, tenant_id):
        if self.fail:
            raise RuntimeError("db down")
        return self.limits if tenant_id == "tenant-a" else EffectiveLimits(600, 10**9, frozenset())

    async def used_this_month(self, tenant_id):
        return self.used


class Pipe:
    def __init__(self):
        self.calls = 0

    async def verify(self, command):
        self.calls += 1
        return VERIFY

    async def run_recorded(self, tenant_id, key_prefix, request_id, photos, ir_image, challenge_id):
        self.calls += 1
        return SEEN


def build(reader, enforce=False, counter=None, with_limits=True):
    app, pipe = create_app(), Pipe()
    effective = EffectiveLimitService(reader)
    counter = counter or Counter()
    app.state.verify_guard = app.state.liveness_guard = Guard()
    app.state.tenant_gate = tenant_gate()
    app.state.rate_limiter = RateLimitDependency(counter, SecuritySettings(environment="test"), limits=effective if with_limits else None)
    app.state.allowance = AllowanceService(effective, reader, enforce)
    app.state.feature_check = FeatureCheckService(effective)
    app.state.pipelines = PipelineDependency(verify=pipe, liveness=pipe)
    return TestClient(app, base_url="https://testserver"), pipe, counter, reader


def verify(c):
    return c.post("/v1/faces/verify", json=VERIFY_BODY, headers={"X-API-Key": "good"})


def liveness(c, body=LIVE_BODY):
    return c.post("/v1/faces/liveness", json=body, headers={"X-API-Key": "good"})


def on(*names, rpm=60, allowance=1000):
    return EffectiveLimits(rpm, allowance, frozenset(names))


class TestRequestLimit:
    def test_the_tenants_saved_limit_is_counted_and_shown(self):
        """@tc TC-PLT02-005-J01"""
        c, _, counter, _ = build(Reader(on(rpm=3)))
        replies = [verify(c) for _ in range(4)]
        assert [r.status_code for r in replies] == [200, 200, 200, 429]
        assert replies[0].headers["X-RateLimit-Limit"] == "3" and replies[0].headers["X-RateLimit-Remaining"] == "2"
        assert replies[3].json()["error"]["code"] == "RATE_LIMITED" and replies[3].headers["Retry-After"] == "30" and replies[3].headers["X-RateLimit-Limit"] == "3"
        assert set(counter.limits) == {3}

    def test_a_saved_change_is_in_force_on_the_next_call(self):
        """@tc TC-PLT02-004-J03"""
        c, _, counter, reader = build(Reader(on(rpm=60)))
        verify(c)
        reader.limits = on(rpm=5)
        verify(c)
        assert counter.limits == [60, 5]

    def test_without_a_reader_the_platform_setting_stays(self):
        """@tc TC-PLT02-005-J02"""
        c, _, counter, _ = build(Reader(on(rpm=3)), with_limits=False)
        assert verify(c).headers["X-RateLimit-Limit"] == "600"

    def test_a_failing_limit_read_is_503_and_nothing_runs(self):
        """@tc TC-PLT02-005-E01"""
        c, pipe, _, _ = build(Reader(on(), fail=True))
        r = verify(c)
        assert r.status_code == 503 and pipe.calls == 0 and "db down" not in r.text

    def test_the_refusal_shows_only_this_keys_figures(self):
        """@tc TC-PLT02-005-S01"""
        c, _, _, _ = build(Reader(on(rpm=1)))
        verify(c)
        body = verify(c).text
        assert "tenant-a" not in body and "1000" not in body


class TestAllowance:
    def test_the_whole_allowance_used_is_refused_429_when_switched_on(self):
        """@tc TC-PLT02-006-J04"""
        c, pipe, _, _ = build(Reader(on(allowance=100), used=100), enforce=True)
        r = verify(c)
        assert r.status_code == 429 and r.json()["error"]["code"] == "ALLOWANCE_EXCEEDED" and pipe.calls == 0
        assert "100" not in r.text

    def test_one_check_left_still_runs(self):
        """@tc TC-PLT02-006-J05"""
        c, pipe, _, _ = build(Reader(on(allowance=100), used=99), enforce=True)
        assert verify(c).status_code == 200 and pipe.calls == 1

    def test_with_the_setting_off_the_check_runs_over_the_allowance(self):
        """@tc TC-PLT02-006-J06"""
        c, pipe, _, _ = build(Reader(on(allowance=100), used=500), enforce=False)
        assert verify(c).status_code == 200 and pipe.calls == 1


class TestCapabilities:
    def test_the_standalone_check_is_refused_403_until_it_is_switched_on(self):
        """@tc TC-PLT02-007-J04"""
        c, pipe, _, reader = build(Reader(on()))
        r = liveness(c)
        assert r.status_code == 403 and r.json()["error"]["code"] == "FEATURE_NOT_ENABLED" and pipe.calls == 0
        reader.limits = on("standalone_liveness")
        assert liveness(c).status_code == 200 and pipe.calls == 1

    def test_an_infrared_picture_needs_the_infrared_capability(self):
        """@tc TC-PLT02-007-J05"""
        c, pipe, _, reader = build(Reader(on("standalone_liveness")))
        r = liveness(c, {**LIVE_BODY, "ir_image": "QUJD"})
        assert r.status_code == 403 and r.json()["error"]["code"] == "FEATURE_NOT_ENABLED" and pipe.calls == 0
        reader.limits = on("standalone_liveness", "infrared")
        assert liveness(c, {**LIVE_BODY, "ir_image": "QUJD"}).status_code == 200

    def test_a_flag_in_the_body_cannot_switch_a_capability_on(self):
        """@tc TC-PLT02-007-S01"""
        c, pipe, _, _ = build(Reader(on()))
        for extra in ({"standalone_liveness": True}, {"features": ["infrared"]}, {"tenant_id": "tenant-b"}):
            assert liveness(c, {**LIVE_BODY, **extra}).status_code in (400, 403, 422)
        assert pipe.calls == 0

    def test_a_failing_read_is_503(self):
        """@tc TC-PLT02-007-E01"""
        c, pipe, _, _ = build(Reader(on("standalone_liveness"), fail=True))
        assert liveness(c).status_code == 503 and pipe.calls == 0


class TestAllowanceR119:
    def test_a_standalone_check_over_the_allowance_is_refused_429(self):
        """@tc TC-PLT02-006-J07"""
        c, pipe, _, _ = build(Reader(on("standalone_liveness", allowance=100), used=100), enforce=True)
        r = liveness(c)
        assert r.status_code == 429 and r.json()["error"]["code"] == "ALLOWANCE_EXCEEDED" and pipe.calls == 0

    def test_a_standalone_check_with_room_left_runs(self):
        """@tc TC-PLT02-006-J08"""
        c, pipe, _, _ = build(Reader(on("standalone_liveness", allowance=100), used=99), enforce=True)
        assert liveness(c).status_code == 200 and pipe.calls == 1

    def test_the_allowance_is_enforced_unless_the_platform_switches_it_off(self):
        """@tc TC-PLT02-006-J09"""
        assert SecuritySettings(environment="test").enforce_monthly_allowance is True
        assert SecuritySettings(environment="test", enforce_monthly_allowance=False).enforce_monthly_allowance is False
