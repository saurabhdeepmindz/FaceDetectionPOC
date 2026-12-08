"""
@file     libs/tenants/services/test_tenant_limit_services.py
@module   Tenant limits
@description
  Tests of the limit reader, the allowance rule and the capability check.
  In plain words: a saved value is read on every call; an empty or failing read is 503; the allowance only refuses when switched on; a capability that is off is 403.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005, US-PLT02-006, US-PLT02-007
@subtask  ST-PLT02-005-BE-03
"""
import asyncio

import pytest

from libs.common import ServiceUnavailableException
from libs.tenants import (
    AllowanceExceededException,
    AllowanceService,
    EffectiveLimits,
    EffectiveLimitService,
    Feature,
    FeatureCheckService,
    FeatureNotEnabledException,
)


class Reader:
    def __init__(self, found=None, used=0, fail=False):
        self.found, self.used, self.fail, self.reads = found, used, fail, 0

    async def describe(self, tenant_id):
        self.reads += 1
        if self.fail:
            raise RuntimeError("db down password=hunter2")
        return self.found

    async def used_this_month(self, tenant_id):
        if self.fail:
            raise RuntimeError("db down")
        return self.used


def limits(rpm=60, allowance=1000, *on):
    return EffectiveLimits(rpm, allowance, frozenset(on))


def run(coro):
    return asyncio.run(coro)


class TestEffectiveLimitService:
    def test_it_reads_the_saved_value_on_every_call(self):
        """@tc TC-PLT02-004-J02"""
        reader = Reader(limits(60))
        svc = EffectiveLimitService(reader)
        assert run(svc.requests_per_minute("t")) == 60
        reader.found = limits(5)
        assert run(svc.requests_per_minute("t")) == 5 and reader.reads == 2

    def test_a_failing_or_empty_read_is_503_never_no_limit(self):
        """@tc TC-PLT02-005-E01"""
        for reader in (Reader(fail=True), Reader(None)):
            with pytest.raises(ServiceUnavailableException) as seen:
                run(EffectiveLimitService(reader).limits("t"))
            assert "hunter2" not in str(seen.value) and seen.value.__cause__ is None


class TestAllowanceService:
    def test_with_the_setting_off_nothing_is_read_or_refused(self):
        """@tc TC-PLT02-006-J01"""
        reader = Reader(limits(60, 10), used=999)
        run(AllowanceService(EffectiveLimitService(reader), reader, enforce=False).require_room("t"))
        assert reader.reads == 0

    def test_with_the_setting_on_the_whole_allowance_used_is_refused_429_and_one_less_is_not(self):
        """@tc TC-PLT02-006-J02"""
        under, over = Reader(limits(60, 10), used=9), Reader(limits(60, 10), used=10)
        run(AllowanceService(EffectiveLimitService(under), under, True).require_room("t"))
        with pytest.raises(AllowanceExceededException) as seen:
            run(AllowanceService(EffectiveLimitService(over), over, True).require_room("t"))
        assert (seen.value.http_status, seen.value.code) == (429, "ALLOWANCE_EXCEEDED") and "10" not in seen.value.message

    def test_lowering_the_allowance_below_the_used_count_refuses_the_next_check(self):
        """@tc TC-PLT02-006-J03"""
        reader = Reader(limits(60, 1000), used=500)
        svc = AllowanceService(EffectiveLimitService(reader), reader, True)
        run(svc.require_room("t"))
        reader.found = limits(60, 400)
        with pytest.raises(AllowanceExceededException):
            run(svc.require_room("t"))

    def test_a_failing_read_is_503(self):
        """@tc TC-PLT02-006-E01"""
        reader = Reader(limits(60, 10))
        reader.used_this_month = Reader(fail=True).used_this_month
        with pytest.raises(ServiceUnavailableException):
            run(AllowanceService(EffectiveLimitService(reader), reader, True).require_room("t"))


class TestFeatureCheckService:
    def test_a_capability_that_is_off_or_missing_is_403_and_on_passes(self):
        """@tc TC-PLT02-007-J02"""
        svc = FeatureCheckService(EffectiveLimitService(Reader(limits(60, 10, "infrared"))))
        run(svc.require("t", Feature.INFRARED))
        with pytest.raises(FeatureNotEnabledException) as seen:
            run(svc.require("t", Feature.STANDALONE_LIVENESS))
        assert (seen.value.http_status, seen.value.code) == (403, "FEATURE_NOT_ENABLED")

    def test_a_change_is_in_force_from_the_next_request(self):
        """@tc TC-PLT02-007-J03"""
        reader = Reader(limits(60, 10))
        svc = FeatureCheckService(EffectiveLimitService(reader))
        with pytest.raises(FeatureNotEnabledException):
            run(svc.require("t", Feature.INFRARED))
        reader.found = limits(60, 10, "infrared")
        run(svc.require("t", Feature.INFRARED))

    def test_a_failing_read_is_503_and_a_name_that_is_not_a_capability_is_refused(self):
        """@tc TC-PLT02-007-E01"""
        with pytest.raises(ServiceUnavailableException):
            run(FeatureCheckService(EffectiveLimitService(Reader(fail=True))).require("t", Feature.INFRARED))
        with pytest.raises(ValueError):
            run(FeatureCheckService(EffectiveLimitService(Reader(limits()))).require("t", "teleport"))
