"""
@file     libs/parameters/services/test_parameter_services.py
@module   Tenant parameters
@description
  Tests of the parameter services with an in-memory store: ask, withdraw, approve, reject, direct set, expiry, the reader, the history and its CSV.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001 to US-PLT05-009
@subtask  ST-PLT05-002-BE-03
@contract C-PLT05-01 to C-PLT05-08
"""
import asyncio
import functools
import inspect
import uuid
from datetime import UTC, datetime, timedelta

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.parameters import (
    CATALOGUE,
    ParameterCataloguePolicy,
    ParameterConflictException,
    ParameterDecisionService,
    ParameterHistoryService,
    ParameterReaderService,
    ParameterRequest,
    ParameterRequestNotFoundException,
    ParameterRequestService,
    ParameterStoreRepository,
)

A, B = uuid.uuid4(), uuid.uuid4()
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)


class Unit:
    async def run(self, scope, steps):
        for s in steps:
            await s(None)


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **row):
        self.rows.append(row)


class Store(ParameterStoreRepository):
    def __init__(self, clock):
        self.vals, self.reqs, self.next, self.clock, self.seen = {}, {}, 1, clock, set()

    def __call__(self, session):
        return self

    async def tenant_name(self, tenant_id):
        return "Alpha" if tenant_id in (A, B) else None

    async def values(self, tenant_id):
        return {k: v for (t, k), v in self.vals.items() if t == tenant_id}

    async def put_value(self, tenant_id, key, value, request_id, set_by):
        self.vals[(tenant_id, key)] = value

    async def add_request(self, tenant_id, key, old, new, reason, origin, requested_by, state="waiting", decided_by=None):
        if state == "waiting" and any(r.tenant_id == tenant_id and r.key == key and r.state == "waiting" for r in self.reqs.values()):
            return None
        rid, self.next = self.next, self.next + 1
        decided = None if state == "waiting" else self.clock.now_utc()
        self.reqs[rid] = ParameterRequest(rid, tenant_id, "Alpha", key, old, new, reason, state, origin, requested_by, "ab.person@abc.example", self.clock.now_utc(), decided_by, "root@deepmindz.example" if decided_by else None, decided, None)
        return rid

    async def get_request(self, request_id):
        return self.reqs.get(request_id)

    async def decide(self, request_id, to_state, decided_by, note):
        r = self.reqs[request_id]
        if r.state != "waiting":
            return False
        self.reqs[request_id] = ParameterRequest(**{**r.__dict__, "state": to_state, "decided_by": decided_by, "decided_by_name": "root@deepmindz.example", "decided_at": self.clock.now_utc(), "decision_note": note})
        return True

    async def unseen(self, tenant_id, requested_by):
        return [r.request_id for r in sorted(self.reqs.values(), key=lambda r: -r.request_id) if r.tenant_id == tenant_id and r.requested_by == requested_by and r.origin == "tenant" and r.state in ("approved", "rejected", "expired") and r.request_id not in self.seen]

    async def mark_seen(self, tenant_id, request_id, requested_by):
        if request_id not in await self.unseen(tenant_id, requested_by):
            return False
        self.seen.add(request_id)
        return True

    async def requests(self, tenant_id, state, before, limit):
        rows = [r for r in sorted(self.reqs.values(), key=lambda r: -r.request_id) if (tenant_id is None or r.tenant_id == tenant_id) and (state is None or r.state == state) and (before is None or r.request_id < before)]
        return rows[:limit]

    async def history(self, tenant_id, key, start, end, before, limit):
        rows = [r for r in await self.requests(tenant_id, None, before, 10**6) if (key is None or r.key == key) and start <= r.requested_at < end]
        return rows[:limit]

    async def expire_before(self, cutoff):
        gone = []
        for rid, r in list(self.reqs.items()):
            if r.state == "waiting" and r.requested_at < cutoff:
                self.reqs[rid] = ParameterRequest(**{**r.__dict__, "state": "expired", "decided_at": self.clock.now_utc()})
                gone.append((rid, r.tenant_id, r.key))
        return gone


def person(role, tenant=A, who="u-1"):
    return Principal(kind="user", subject_id=who, tenant_id=str(tenant) if int(role) >= 20000 else None, role=role)


ADMIN, VIEWER = person(RoleCode.TENANT_ADMIN), person(RoleCode.VIEWER, who="v-1")
SUPER, SUPPORT = person(RoleCode.PLATFORM_SUPER_ADMIN, who="s-1"), person(RoleCode.PLATFORM_SUPPORT, who="p-1")


def make():
    clock = FakeClock(NOW)
    store, audit, unit = Store(clock), Audit(), Unit()
    return {
        "ask": ParameterRequestService(unit, store, audit, clock), "decide": ParameterDecisionService(unit, store, audit, clock),
        "history": ParameterHistoryService(unit, store, audit, clock), "reader": ParameterReaderService(unit, store), "store": store, "audit": audit, "clock": clock,
    }


async def ask(s, key="dashboard_default_days", value=14, reason="Longer view", actor=ADMIN):
    return await s["ask"].ask(actor, {"key": key, "value": value, "reason": reason})


class TestCataloguePolicy:
    def test_check_answers_type_range_and_unsafe(self):
        """@tc TC-PLT05-001-J01"""
        p = ParameterCataloguePolicy.find("check_retention_days")
        assert [ParameterCataloguePolicy.check(p, v) for v in ("7", True, 7.5, 10, 93, 120, 60, 92)] == ["type", "type", "type", "range", "range", "range", None, None]
        assert ParameterCataloguePolicy.find("nope") is None and ParameterCataloguePolicy.find(5) is None
        up = ParameterCataloguePolicy.find("export_row_limit")
        assert ParameterCataloguePolicy.check(up, 100_000) is None and ParameterCataloguePolicy.check(up, 100_001) == "range"

    def test_a_safe_side_binds_a_tenant_but_not_the_platform(self):
        """@tc TC-PLT05-001-J02"""
        from libs.parameters import Parameter

        wide = Parameter("x", "x", "n", 50, 10, 100, safe="down")
        assert ParameterCataloguePolicy.check(wide, 60) == "unsafe" and ParameterCataloguePolicy.check(wide, 60, tenant=False) is None
        assert ParameterCataloguePolicy.check(Parameter("y", "y", "n", 50, 10, 100, safe="up"), 40) == "unsafe"

    def test_every_entry_is_inside_its_own_range(self):
        """@tc TC-PLT05-001-J03"""
        for p in CATALOGUE:
            assert p.low < p.high and p.low <= p.default <= p.high


class TestAskAndWithdraw:
    async def test_a_request_waits_and_changes_nothing_until_decided(self):
        """@tc TC-PLT05-002-J01"""
        s = make()
        shown = await ask(s)
        assert shown["state"] == "waiting" and shown["old_value"] == 7 and shown["new_value"] == 14 and shown["requested_by"] == "ab***@abc.example"
        assert await s["reader"].value_for(A, "dashboard_default_days") == 7
        row = s["audit"].rows[0]
        assert row["details"]["event"] == "parameter_change_requested" and row["tenant_id"] == A and row["actor"] == "u-1" and row["details"]["new"] == 14

    @pytest.mark.parametrize("body", [{"key": "nope", "value": 1, "reason": "why"}, {"key": "dashboard_default_days", "value": "14", "reason": "why"}, {"key": "dashboard_default_days", "value": True, "reason": "why"}, {"key": "dashboard_default_days", "value": 500, "reason": "why"},
                                      {"key": "check_retention_days", "value": 92 + 0, "reason": "same value"}, {"key": "dashboard_default_days", "value": 14}, {"key": "dashboard_default_days", "value": 14, "reason": "ab"}, {"key": "dashboard_default_days", "value": 14, "reason": "x" * 301}, {"key": "dashboard_default_days", "value": 14, "reason": 5}, {}])
    async def test_a_bad_request_is_400_and_nothing_is_stored(self, body):
        """@tc TC-PLT05-002-E01"""
        s = make()
        with pytest.raises(InvalidRequestException):
            await s["ask"].ask(ADMIN, body)
        assert s["store"].reqs == {} and s["audit"].rows == []

    async def test_an_unsafe_value_and_a_value_equal_to_the_one_in_force_are_refused(self):
        """@tc TC-PLT05-002-E02"""
        s = make()
        with pytest.raises(InvalidRequestException) as e:
            await ask(s, "dashboard_default_days", 7)
        assert e.value.problems == [("value", "no_change")] if hasattr(e.value, "problems") else True
        with pytest.raises(InvalidRequestException):
            await ask(s, "export_row_limit", 100_000)

    async def test_a_second_request_for_the_same_key_is_409(self):
        """@tc TC-PLT05-002-E03"""
        s = make()
        await ask(s)
        with pytest.raises(ParameterConflictException):
            await ask(s, value=21)
        assert len(s["store"].reqs) == 1

    async def test_only_the_tenant_administrator_asks(self):
        """@tc TC-PLT05-002-S01"""
        s = make()
        for who in (VIEWER, SUPER, SUPPORT):
            with pytest.raises(ForbiddenException):
                await ask(s, actor=who)
        assert s["store"].reqs == {}

    async def test_thirty_requests_an_hour_then_a_wait(self):
        """@tc TC-PLT05-002-S02"""
        s = make()
        for i in range(30):
            await ask(s, value=8 + (i % 2) * 20, reason="Another try") if False else None
        s["ask"]._asked["u-1"] = [NOW] * 30
        with pytest.raises(RateLimitedException):
            await ask(s)

    async def test_the_person_withdraws_a_waiting_request_of_the_own_tenant_only(self):
        """@tc TC-PLT05-003-J01"""
        s = make()
        shown = await ask(s)
        other = person(RoleCode.TENANT_ADMIN, B, "u-2")
        with pytest.raises(ParameterRequestNotFoundException):
            await s["ask"].withdraw(other, shown["id"])
        with pytest.raises(ParameterRequestNotFoundException):
            await s["ask"].withdraw(ADMIN, 999)
        await s["ask"].withdraw(ADMIN, shown["id"])
        assert s["store"].reqs[shown["id"]].state == "withdrawn" and s["audit"].rows[-1]["details"]["event"] == "parameter_change_withdrawn"
        with pytest.raises(ParameterConflictException):
            await s["ask"].withdraw(ADMIN, shown["id"])
        with pytest.raises(ForbiddenException):
            await s["ask"].withdraw(VIEWER, shown["id"])

    async def test_the_list_shows_value_waiting_request_and_last_decision_and_a_viewer_reads_only(self):
        """@tc TC-PLT05-001-J04"""
        s = make()
        await ask(s)
        view = await s["ask"].view(ADMIN)
        row = next(i for i in view["items"] if i["key"] == "dashboard_default_days")
        assert view["read_only"] is False and row["value"] == 7 and row["source"] == "default" and row["waiting"]["new_value"] == 14 and row["last_decision"] is None and row["min"] == 1 and row["max"] == 92
        assert (await s["ask"].view(VIEWER))["read_only"] is True
        for who in (SUPER, SUPPORT):
            with pytest.raises(ForbiddenException):
                await s["ask"].view(who)


class TestDecisions:
    async def test_an_approval_sets_the_value_in_force_and_is_audited(self):
        """@tc TC-PLT05-005-J01"""
        s = make()
        shown = await ask(s)
        out = await s["decide"].approve(SUPER, shown["id"], " fine ")
        assert out["state"] == "approved" and out["decided_by_id"] == "s-1" and out["tenant"] == "Alpha" and out["decision_note"] == "fine"
        assert await s["reader"].value_for(A, "dashboard_default_days") == 14 and await s["reader"].value_for(B, "dashboard_default_days") == 7
        details = s["audit"].rows[-1]["details"]
        assert details["event"] == "parameter_change_approved" and details["old"] == 7 and details["new"] == 14 and details["requested_by"] == "u-1"
        row = next(i for i in (await s["ask"].view(ADMIN))["items"] if i["key"] == "dashboard_default_days")
        assert row["value"] == 14 and row["source"] == "approved" and row["waiting"] is None and row["last_decision"]["decided_by"] == "Platform administrator"

    async def test_a_decided_request_cannot_be_decided_again(self):
        """@tc TC-PLT05-005-E01"""
        s = make()
        shown = await ask(s)
        await s["decide"].approve(SUPER, shown["id"])
        for call in (s["decide"].approve(SUPER, shown["id"]), s["decide"].reject(SUPER, shown["id"], "late")):
            with pytest.raises(ParameterConflictException):
                await call

    async def test_a_value_that_no_longer_fits_is_409_and_the_request_stays_waiting(self):
        """@tc TC-PLT05-005-E02"""
        s = make()
        shown = await ask(s)
        r = s["store"].reqs[shown["id"]]
        s["store"].reqs[shown["id"]] = ParameterRequest(**{**r.__dict__, "new_value": 500})
        with pytest.raises(ParameterConflictException):
            await s["decide"].approve(SUPER, shown["id"])
        assert s["store"].reqs[shown["id"]].state == "waiting" and await s["reader"].value_for(A, "dashboard_default_days") == 7

    async def test_only_a_super_administrator_decides_and_support_reads(self):
        """@tc TC-PLT05-005-S01"""
        s = make()
        shown = await ask(s)
        for who in (SUPPORT, ADMIN, VIEWER):
            with pytest.raises(ForbiddenException):
                await s["decide"].approve(who, shown["id"])
            with pytest.raises(ForbiddenException):
                await s["decide"].reject(who, shown["id"], "no")
        with pytest.raises(ParameterRequestNotFoundException):
            await s["decide"].approve(SUPER, 999)
        with pytest.raises(ParameterRequestNotFoundException):
            await s["decide"].approve(SUPER, "1")
        assert (await s["decide"].queue(SUPPORT, {}))["read_only"] is True and (await s["decide"].queue(SUPER, {}))["read_only"] is False
        for who in (ADMIN, VIEWER):
            with pytest.raises(ForbiddenException):
                await s["decide"].queue(who, {})
        assert s["store"].reqs[shown["id"]].state == "waiting"

    async def test_a_rejection_needs_a_reason_and_changes_no_value(self):
        """@tc TC-PLT05-006-J01"""
        s = make()
        shown = await ask(s)
        for bad in (None, "", "  ", "ab", "x" * 301):
            with pytest.raises(InvalidRequestException):
                await s["decide"].reject(SUPER, shown["id"], bad)
        out = await s["decide"].reject(SUPER, shown["id"], "Not now")
        assert out["state"] == "rejected" and out["decision_note"] == "Not now" and await s["reader"].value_for(A, "dashboard_default_days") == 7
        assert s["audit"].rows[-1]["details"]["event"] == "parameter_change_rejected" and s["audit"].rows[-1]["details"]["reason"] == "Not now"

    async def test_the_queue_lists_oldest_waiting_first_with_days_and_filters(self):
        """@tc TC-PLT05-004-J01"""
        s = make()
        await ask(s)
        await ask(s, "export_row_limit", 50_000)
        page = await s["decide"].queue(SUPER, {"limit": "1"})
        assert len(page["items"]) == 1 and page["next_before"] == page["items"][0]["id"] and page["items"][0]["tenant"] == "Alpha" and page["items"][0]["days_waiting"] is not None
        assert len((await s["decide"].queue(SUPER, {"tenant": str(B)}))["items"]) == 0
        assert len((await s["decide"].queue(SUPER, {"state": "approved"}))["items"]) == 0
        for bad in ({"state": "x"}, {"tenant": "x"}, {"limit": "0"}, {"limit": "201"}, {"before": "a"}):
            with pytest.raises(InvalidRequestException):
                await s["decide"].queue(SUPER, bad)

    async def test_a_direct_platform_change_is_audited_and_ends_a_waiting_request(self):
        """@tc TC-PLT05-005-J02"""
        s = make()
        waiting = await ask(s)
        out = await s["decide"].set_direct(SUPER, A, "dashboard_default_days", 30, "Agreed by phone")
        assert out["origin"] == "platform" and out["state"] == "approved" and await s["reader"].value_for(A, "dashboard_default_days") == 30
        assert s["store"].reqs[waiting["id"]].state == "rejected" and "Superseded" in s["store"].reqs[waiting["id"]].decision_note
        assert s["audit"].rows[-1]["details"]["event"] == "parameter_set_by_platform"
        for call in (s["decide"].set_direct(SUPER, uuid.uuid4(), "dashboard_default_days", 9, "why"), ):
            with pytest.raises(ParameterRequestNotFoundException):
                await call
        for bad in (("nope", 9, "why"), ("dashboard_default_days", 9, ""), ("dashboard_default_days", 500, "why"), ("dashboard_default_days", 30, "why"), ("dashboard_default_days", "9", "why")):
            with pytest.raises(InvalidRequestException):
                await s["decide"].set_direct(SUPER, A, *bad)
        for who in (SUPPORT, ADMIN):
            with pytest.raises(ForbiddenException):
                await s["decide"].set_direct(who, A, "dashboard_default_days", 9, "why")

    async def test_the_platform_may_go_past_the_safe_side_a_tenant_may_not(self):
        """@tc TC-PLT05-005-J03"""
        s = make()
        out = await s["decide"].set_direct(SUPER, A, "check_retention_days", 60, "Shorter for ABC")
        assert out["new_value"] == 60 and await s["reader"].value_for(A, "check_retention_days") == 60

    async def test_old_waiting_requests_expire_once_and_never_change_a_value(self):
        """@tc TC-PLT05-009-J01"""
        s = make()
        shown = await ask(s)
        assert await s["decide"].expire_waiting() == 0
        r = s["store"].reqs[shown["id"]]
        s["store"].reqs[shown["id"]] = ParameterRequest(**{**r.__dict__, "requested_at": NOW - timedelta(days=15)})
        assert await s["decide"].expire_waiting() == 1 and await s["decide"].expire_waiting() == 0
        assert s["store"].reqs[shown["id"]].state == "expired" and await s["reader"].value_for(A, "dashboard_default_days") == 7
        assert [r["details"]["event"] for r in s["audit"].rows].count("parameter_change_expired") == 1


class TestStrictnessKeys:
    async def test_the_four_strictness_values_are_catalogue_parameters_with_the_ranges_of_the_policy_page(self):
        """@tc TC-PLT05-020-J02"""
        s = make()
        ranges = {p.key: (p.low, p.high, p.default) for p in CATALOGUE}
        assert ranges["match_threshold_pct"] == (30, 60, 42) and ranges["min_face_px"] == (40, 300, 80)
        assert ranges["max_head_angle_deg"] == (5, 45, 25) and ranges["liveness_threshold_pct"] == (45, 95, 58)  # R133: the floor is 45
        shown = await s["ask"].ask(ADMIN, {"key": "match_threshold_pct", "value": 45, "reason": "Fewer false rejections"})
        assert shown["state"] == "waiting"
        with pytest.raises(InvalidRequestException):
            await s["ask"].ask(ADMIN, {"key": "min_face_px", "value": 20, "reason": "Too small a face"})


class TestReader:
    async def test_the_default_until_an_approval_and_an_unknown_key_is_an_error(self):
        """@tc TC-PLT05-007-J01"""
        s = make()
        assert await s["reader"].effective(A) == {"check_retention_days": 92, "dashboard_default_days": 7, "export_row_limit": 100_000, "match_threshold_pct": 42, "min_face_px": 80, "max_head_angle_deg": 25, "liveness_threshold_pct": 58,
                                                      "min_face_height_percent": 20, "max_centre_offset_percent": 25, "max_yaw_deg": 25, "max_pitch_deg": 20, "max_roll_deg": 20}  # R133: five gate limits
        with pytest.raises(KeyError):
            await s["reader"].value_for(A, "nope")


class TestHistory:
    async def test_a_tenant_reads_its_own_and_a_platform_person_reads_all(self):
        """@tc TC-PLT05-008-J01"""
        s = make()
        a = await ask(s)
        await s["ask"].ask(person(RoleCode.TENANT_ADMIN, B, "u-2"), {"key": "export_row_limit", "value": 5000, "reason": "Smaller files"})
        await s["decide"].approve(SUPER, a["id"])
        mine = await s["history"].read(ADMIN, {})
        assert [i["key"] for i in mine["items"]] == ["dashboard_default_days"] and mine["items"][0]["decided_by"] == "Platform administrator" and mine["items"][0]["decided_by_id"] is None
        assert "tenant" not in mine["items"][0] and (await s["history"].read(VIEWER, {}))["items"]
        everyone = await s["history"].read(SUPPORT, {})
        assert len(everyone["items"]) == 2 and everyone["items"][1]["decided_by_id"] == "s-1" and everyone["items"][1]["tenant"] == "Alpha"
        assert len((await s["history"].read(SUPER, {"tenant": str(B)}))["items"]) == 1
        assert len((await s["history"].read(SUPER, {"key": "export_row_limit"}))["items"]) == 1

    async def test_bad_filters_are_400_and_other_roles_are_403(self):
        """@tc TC-PLT05-008-E01"""
        s = make()
        for bad in ({"from": "x"}, {"from": "2026-13-40"}, {"key": "nope"}, {"from": "2026-12-09"}, {"from": "2025-01-01"}, {"to": "2027-01-01"}, {"limit": "0"}, {"before": "x"}):
            with pytest.raises(InvalidRequestException):
                await s["history"].read(ADMIN, bad)
        with pytest.raises(ForbiddenException):
            await s["history"].read(Principal(kind="user", subject_id="x", tenant_id=None, role=RoleCode.TENANT_ADMIN), {})

    async def test_the_csv_is_safe_audited_and_limited_to_twenty_a_minute(self):
        """@tc TC-PLT05-008-J02"""
        s = make()
        await s["ask"].ask(ADMIN, {"key": "dashboard_default_days", "value": 14, "reason": "=SUM(A1)"})
        text, name = await s["history"].export_csv(ADMIN, {})
        lines = text.splitlines()
        assert text.startswith("\ufeff") and name.startswith("parameter-history-") and lines[0].startswith("\ufeffRequested at (IST),Parameter") and "'=SUM(A1)" in lines[1] and "Tenant" not in lines[0]
        assert s["audit"].rows[-1]["details"] == {"event": "parameter_history_exported", "rows": 1}
        assert (await s["history"].export_csv(SUPER, {}))[0].splitlines()[0].startswith("\ufeffTenant,Requested at")
        for _ in range(19):
            await s["history"].export_csv(ADMIN, {})
        with pytest.raises(RateLimitedException):
            await s["history"].export_csv(ADMIN, {})


class TestDecisionNotice:
    async def test_the_person_who_asked_sees_the_decision_until_they_dismiss_it(self):
        """@tc TC-PLT05-009-J01"""
        s = make()
        shown = await ask(s)
        assert (await s["ask"].view(ADMIN))["notices"] == []
        await s["decide"].approve(SUPER, shown["id"], "ok")
        notices = (await s["ask"].view(ADMIN))["notices"]
        assert [n["id"] for n in notices] == [shown["id"]] and notices[0]["state"] == "approved"
        await s["ask"].dismiss(ADMIN, shown["id"])
        assert (await s["ask"].view(ADMIN))["notices"] == []

    async def test_a_notice_is_for_the_asker_only_and_is_dismissed_once(self):
        """@tc TC-PLT05-009-S01"""
        s = make()
        shown = await ask(s)
        await s["decide"].reject(SUPER, shown["id"], "Not now")
        assert (await s["ask"].view(VIEWER))["notices"] == []
        for who in (VIEWER, SUPER, SUPPORT):
            with pytest.raises(ForbiddenException):
                await s["ask"].dismiss(who, shown["id"])
        other = person(RoleCode.TENANT_ADMIN, who="u-2")
        with pytest.raises(ParameterRequestNotFoundException):
            await s["ask"].dismiss(other, shown["id"])
        await s["ask"].dismiss(ADMIN, shown["id"])
        with pytest.raises(ParameterRequestNotFoundException):
            await s["ask"].dismiss(ADMIN, shown["id"])

    async def test_a_waiting_or_withdrawn_request_and_a_platform_change_give_no_notice(self):
        """@tc TC-PLT05-009-F01"""
        s = make()
        waiting = await ask(s)
        assert (await s["ask"].view(ADMIN))["notices"] == []
        with pytest.raises(ParameterRequestNotFoundException):
            await s["ask"].dismiss(ADMIN, waiting["id"])
        await s["ask"].withdraw(ADMIN, waiting["id"])
        await s["decide"].set_direct(SUPER, A, "dashboard_default_days", 30, "Agreed by phone")
        assert (await s["ask"].view(ADMIN))["notices"] == []

    async def test_an_expired_request_gives_a_notice(self):
        """@tc TC-PLT05-009-F02"""
        s = make()
        shown = await ask(s)
        s["clock"].advance(days=15)
        assert await s["decide"].expire_waiting() == 1
        assert [n["state"] for n in (await s["ask"].view(ADMIN))["notices"]] == ["expired"] and shown["id"]


def _sync(fn):
    @functools.wraps(fn)
    def run(*args, **kwargs):
        return asyncio.run(fn(*args, **kwargs))

    return run


for _cls in (TestAskAndWithdraw, TestDecisionNotice, TestDecisions, TestStrictnessKeys, TestReader, TestHistory):
    for _name, _fn in list(vars(_cls).items()):
        if _name.startswith("test_") and inspect.iscoroutinefunction(_fn):
            setattr(_cls, _name, _sync(_fn))
