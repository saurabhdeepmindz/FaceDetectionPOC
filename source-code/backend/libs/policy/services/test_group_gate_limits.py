"""
@file     libs/policy/services/test_group_gate_limits.py
@module   Match policy
@description
  Tests of the gate limits per group and of their protected change.
  In plain words: only a tenant Administrator may change a group's limits; every limit is held to the platform range; each change is recorded; a group never sees another tenant's rows.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-004-BE-02
"""
import asyncio
import uuid

import pytest

from libs.common import KIND_USER, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.policy import GroupGateLimitService, GroupLimitsNotFoundException
from libs.policy.repositories.group_gate_limit.fakes import MemoryGroupGateLimitRepository
from libs.presence_gate import GateLimitRangePolicy

TENANT, OTHER = uuid.uuid4(), uuid.uuid4()


class Unit:
    async def run(self, scope, steps):
        for step in steps:
            await step(None)


class Audit:
    def __init__(self):
        self.entries = []

    async def record(self, **kw):
        self.entries.append(kw)


def _actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(KIND_USER, "user-1", str(tenant), role=role)


def _service():
    repo, audit = MemoryGroupGateLimitRepository(), Audit()
    return GroupGateLimitService(Unit(), repo, audit), repo, audit


def run(coro):
    return asyncio.run(coro)


class TestGroupGateLimits:
    """
    @class TestGroupGateLimits
    @story US-API04-003, US-API04-004
    @subtask ST-API04-004-BE-02
    In plain words: save, list, reset and the read of the device API.
    """

    def test_save_then_list_and_the_device_side_read(self):
        """
        @tc TC-API04-003-P01
        @story US-API04-003
        In plain words: a saved group shows in the list with the standard values and ranges, and the device API reads it by group id for its own tenant only.
        """
        service, _, _ = _service()
        run(service.save(_actor(), "gate-a", {"max_yaw": 30, "min_height_px": 100}))
        shown = run(service.list(_actor()))
        assert shown["groups"][0]["group_id"] == "gate-a" and shown["groups"][0]["limits"] == {"max_yaw": 30.0, "min_height_px": 100.0}
        assert shown["standard"]["max_yaw"] == 22.0 and shown["ranges"]["max_yaw"] == {"min": 5.0, "max": 45.0}
        assert run(service.limits_for_checks(TENANT)) == {"gate-a": {"max_yaw": 30.0, "min_height_px": 100.0}}
        assert run(service.limits_for_checks(OTHER)) == {}

    def test_each_change_is_recorded_with_old_and_new(self):
        """
        @tc TC-API04-004-P01
        @story US-API04-004
        In plain words: the audit names who, the group, the limit, the old value (the standard the first time) and the new one; an unchanged limit writes nothing.
        """
        service, _, audit = _service()
        run(service.save(_actor(), "gate-a", {"max_yaw": 30}))
        run(service.save(_actor(), "gate-a", {"max_yaw": 30, "max_roll": 15}))
        events = [e["details"] for e in audit.entries]
        assert events[0] == {"event": "gate_limit_changed", "group": "gate-a", "field": "max_yaw", "old": 22.0, "new": 30.0}
        assert [e["field"] for e in events] == ["max_yaw", "max_roll"] and audit.entries[0]["actor"] == "user-1"

    @pytest.mark.parametrize("limits", [{"max_yaw": 90}, {"max_yaw": 0}, {"min_height_px": 80.5}, {"max_yaw": "30"}, {"max_yaw": True}, {"max_yaw": float("nan")}, {"nope": 1}, {}])
    def test_a_limit_outside_the_range_stops_the_whole_save(self, limits):
        """
        @tc TC-API04-004-S01
        @story US-API04-004
        In plain words: out of range, zero, fractional pixels, text, true/false, not a number, an unknown name or nothing at all are refused; the old values stay and the refusal is recorded.
        """
        service, repo, audit = _service()
        run(service.save(_actor(), "gate-a", {"max_yaw": 25}))
        with pytest.raises(InvalidRequestException):
            run(service.save(_actor(), "gate-a", limits))
        assert next(iter(repo.rows.values())).limits == {"max_yaw": 25.0}
        assert audit.entries[-1]["result"] == "refused"

    @pytest.mark.parametrize("role", [RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN])
    def test_only_a_tenant_administrator_may_read_or_change(self, role):
        """
        @tc TC-API04-004-S02
        @story US-API04-004
        In plain words: a Viewer or a platform person is refused on every call and nothing is saved.
        """
        service, repo, _ = _service()
        for call in (lambda: service.list(_actor(role)), lambda: service.save(_actor(role), "g", {"max_yaw": 20}), lambda: service.reset(_actor(role), "g")):
            with pytest.raises(ForbiddenException):
                run(call())
        assert not repo.rows

    def test_a_device_key_is_not_an_administrator(self):
        """
        @tc TC-API04-004-S03
        @story US-API04-004
        In plain words: a principal without a role (a device key) is refused.
        """
        service, _, _ = _service()
        with pytest.raises((ForbiddenException, TypeError)):
            run(service.save(Principal("key", "k1", str(TENANT)), "g", {"max_yaw": 20}))

    @pytest.mark.parametrize("group", ["", "a b", "../x", "x" * 65, None, 5])
    def test_a_group_id_must_be_plain(self, group):
        """
        @tc TC-API04-003-S01
        @story US-API04-003
        In plain words: letters, digits, underscore and dash, 1 to 64; anything else is a 400.
        """
        service, _, _ = _service()
        with pytest.raises(InvalidRequestException):
            run(service.save(_actor(), group, {"max_yaw": 20}))

    def test_reset_removes_the_group_and_a_second_reset_is_404(self):
        """
        @tc TC-API04-003-P02
        @story US-API04-003
        In plain words: after a reset the group uses the standard again; resetting a group with no limits is a 404.
        """
        service, _, audit = _service()
        run(service.save(_actor(), "gate-a", {"max_yaw": 30}))
        run(service.reset(_actor(), "gate-a"))
        assert run(service.limits_for_checks(TENANT)) == {} and audit.entries[-1]["details"]["event"] == "gate_limits_reset"
        with pytest.raises(GroupLimitsNotFoundException):
            run(service.reset(_actor(), "gate-a"))

    def test_another_tenants_rows_are_never_shown_or_removed(self):
        """
        @tc TC-API04-003-S02
        @story US-API04-003
        In plain words: a Tenant Administrator of another tenant sees none of these groups and cannot reset them.
        """
        service, _, _ = _service()
        run(service.save(_actor(), "gate-a", {"max_yaw": 30}))
        assert run(service.list(_actor(tenant=OTHER)))["groups"] == []
        with pytest.raises(GroupLimitsNotFoundException):
            run(service.reset(_actor(tenant=OTHER), "gate-a"))

    def test_the_range_policy_covers_every_standard_value(self):
        """
        @tc TC-API04-004-C01
        @story US-API04-004
        In plain words: each standard gate value lies inside its platform range, so a reset never lands outside it.
        """
        from libs.presence_gate import GateLimits
        assert GateLimitRangePolicy.check(GateLimits().as_figures()) == []
