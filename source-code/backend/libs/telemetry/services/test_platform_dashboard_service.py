"""
@file     libs/telemetry/services/test_platform_dashboard_service.py
@module   Platform dashboard
@description
  Tests of the platform dashboard service.
  In plain words: platform people read counts and times of all tenants or one; a tenant person is refused; bad filters are 400; nothing returned names a person.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-08
@tc       TC-PLT03-020-F01 TC-PLT03-020-S01 TC-PLT03-021-F01
"""
import asyncio
import json
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import ClockService, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.telemetry.repositories.platform_dashboard_read.fakes import T1, FakePlatformDashboardRead
from libs.telemetry.services.platform_dashboard_service import PlatformDashboardService


class _Unit:
    async def run(self, scope, steps):
        for step in steps:
            await step(object())


class _Clock(ClockService):
    def now_utc(self):
        return datetime(2026, 12, 11, 12, 0, tzinfo=UTC)


def make():
    fake = FakePlatformDashboardRead()
    return PlatformDashboardService(_Unit(), lambda _s: fake, _Clock()), fake


def who(role):
    return Principal(kind="user", subject_id="u-1", tenant_id=None, role=role)


def run(coro):
    return asyncio.run(coro)


class TestPlatformDashboardService:
    """
    @class TestPlatformDashboardService
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-08
    In plain words: the tests of the platform dashboard service.
    """

    def test_tiles_mix_reasons_and_busiest_tenants_cover_all_tenants(self):
        """@tc TC-PLT03-020-F01"""
        service, _ = make()
        a = run(service.summary(who(RoleCode.PLATFORM_SUPER_ADMIN), {}))
        assert a["tiles"]["checks"] == 90 and a["tiles"]["verified"] == 80 and a["tiles"]["roaming_filtered"] == 4 and a["tiles"]["spoofs_blocked"] == 2
        assert a["tiles"]["tenants_with_checks"] == 2 and a["tiles"]["latency_p95_ms"] == 240.0
        assert [m["outcome"] for m in a["outcome_mix"]] == ["matched", "not_matched", "refused", "roaming", "spoof"] and sum(m["share_percent"] for m in a["outcome_mix"]) in (99, 100, 101)
        assert [r["name"] for r in a["busiest"]] == ["Alpha Co", "Beta Co"] and a["reasons"][0]["reason"] == "ROAMING_TOO_FAR" and a["has_data"] is True
        assert (a["from"], a["to"]) == ("2026-12-05", "2026-12-11")

    def test_one_tenant_can_be_chosen_and_an_unknown_one_is_refused(self):
        """@tc TC-PLT03-020-F02"""
        service, fake = make()
        one = run(service.summary(who(RoleCode.PLATFORM_SUPPORT), {"tenant": str(T1)}))
        assert one["tiles"]["checks"] == 60 and [r["code"] for r in one["busiest"]] == ["ALPHA"] and fake.seen[-1].tenant == T1
        with pytest.raises(InvalidRequestException):
            run(service.summary(who(RoleCode.PLATFORM_SUPPORT), {"tenant": str(uuid.uuid4())}))

    def test_the_series_has_the_step_and_the_points(self):
        """@tc TC-PLT03-021-F01"""
        service, _ = make()
        s = run(service.series(who(RoleCode.PLATFORM_SUPER_ADMIN), {"from": "2026-12-11", "to": "2026-12-11"}))
        assert s["step"] == "hour" and [p["checks"] for p in s["points"]] == [12, 20] and s["target_ms"] == 250
        assert run(service.series(who(RoleCode.PLATFORM_SUPER_ADMIN), {}))["step"] == "day"

    @pytest.mark.parametrize("role", [RoleCode.TENANT_ADMIN, RoleCode.VIEWER])
    def test_a_tenant_person_is_refused(self, role):
        """@tc TC-PLT03-020-S01"""
        service, _ = make()
        for call in (service.summary, service.series):
            with pytest.raises(ForbiddenException):
                run(call(who(role), {}))

    @pytest.mark.parametrize("query", [{"from": "nope"}, {"to": "2026-12-12"}, {"from": "2026-12-11", "to": "2026-12-01"}, {"from": "2025-01-01"}, {"tenant": "x"}, {"step": "week"}])
    def test_bad_filters_are_400(self, query):
        """@tc TC-PLT03-020-S02"""
        service, _ = make()
        with pytest.raises(InvalidRequestException):
            run(service.summary(who(RoleCode.PLATFORM_SUPER_ADMIN), query) if "step" not in query else service.series(who(RoleCode.PLATFORM_SUPER_ADMIN), query))

    def test_nothing_returned_names_a_person_or_holds_face_data(self):
        """@tc TC-PLT03-020-S03"""
        service, _ = make()
        text = json.dumps([run(service.summary(who(RoleCode.PLATFORM_SUPER_ADMIN), {})), run(service.series(who(RoleCode.PLATFORM_SUPER_ADMIN), {}))]).lower()
        for word in ("external_user", "employee", "embedding", "template", "image", "photo", "full_name", "request_id"):
            assert word not in text
