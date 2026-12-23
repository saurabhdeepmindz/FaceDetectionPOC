"""
@file     libs/policy/services/test_policy_gate_limits.py
@module   Match policy
@description
  Tests of the five tenant gate limits in the policy view, the saved values and the checks (R133).
  In plain words: a limit nobody set shows the standard; a saved limit is read back and used by checks; a limit outside its range stops the whole save and is recorded.
@author   Project team
@version  0.1.0
@status   built
@story    US-TEN06-020
@subtask  ST-TEN06-020-BE-01
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import InvalidRequestException, Principal, RoleCode
from libs.policy import DEFAULT_RANGES, DEFAULT_VALUES, PolicyService, PolicyValues, StoredPolicy
from libs.policy.models.policy_values_model import ALL_FIELDS, GATE_FIELDS, GATE_STANDARD

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 23, 10, tzinfo=UTC)
FOUR = {"match_threshold": 0.45, "min_face_px": 90, "max_head_angle_deg": 20, "liveness_threshold": 0.8}
ADMIN = Principal(kind="user", subject_id="u-1", tenant_id=TENANT, role=RoleCode.TENANT_ADMIN)


class Unit:
    async def run(self, scope, steps):
        for step in steps:
            await step(None)


class Repo:
    def __init__(self, stored=None):
        self.stored, self.puts = stored, []

    def __call__(self, session):
        return self

    async def get(self, tenant):
        return self.stored

    async def put(self, tenant, values, by):
        self.puts.append(values)
        self.stored = StoredPolicy(values, by, NOW)


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        self.rows.append((result, details))


def make(stored=None):
    repo, audit = Repo(stored), Audit()
    return PolicyService(Unit(), repo, audit), repo, audit


def run(coro):
    return asyncio.run(coro)


class TestView:
    def test_a_tenant_that_saved_nothing_sees_the_standard_for_all_nine(self):
        """@tc TC-TEN06-020-P01"""
        service, _, _ = make()
        view = run(service.read(ADMIN))
        assert set(view["policy"]) == set(ALL_FIELDS) and len(ALL_FIELDS) == 9
        assert {f: view["policy"][f] for f in GATE_FIELDS} == GATE_STANDARD == {f: view["defaults"][f] for f in GATE_FIELDS}
        assert view["is_default"] is True

    def test_the_ranges_cover_nine_values_and_the_pass_mark_may_go_to_the_floor(self):
        """@tc TC-TEN06-020-P02"""
        service, _, _ = make()
        ranges = run(service.read(ADMIN))["ranges"]
        assert set(ranges) == set(ALL_FIELDS) and ranges["liveness_threshold"] == {"min": 0.45, "max": 0.95}
        assert ranges["max_pitch_deg"] == {"min": 5, "max": 45} and ranges["min_face_height_percent"] == {"min": 5, "max": 60}

    def test_a_saved_limit_is_shown_and_an_unset_one_shows_the_standard(self):
        """@tc TC-TEN06-020-P03"""
        stored = StoredPolicy(PolicyValues(0.5, 80, 25, 0.5, max_pitch_deg=35), "x", NOW)
        service, _, _ = make(stored)
        policy = run(service.read(ADMIN))["policy"]
        assert policy["max_pitch_deg"] == 35 and policy["max_yaw_deg"] == GATE_STANDARD["max_yaw_deg"]

    def test_the_checks_read_none_for_a_limit_nobody_set(self):
        """@tc TC-TEN06-020-P04"""
        stored = StoredPolicy(PolicyValues(0.5, 80, 25, 0.5, max_pitch_deg=35), "x", NOW)
        service, _, _ = make(stored)
        got = run(service.values_for_checks(uuid.UUID(TENANT)))
        assert got.max_pitch_deg == 35 and got.max_yaw_deg is None
        assert run(make()[0].values_for_checks(uuid.UUID(TENANT))) == DEFAULT_VALUES and DEFAULT_VALUES.max_pitch_deg is None


class TestSave:
    def test_the_five_limits_are_saved_and_each_change_is_audited_with_old_and_new(self):
        """@tc TC-TEN06-020-P05"""
        service, repo, audit = make()
        run(service.save(ADMIN, {**FOUR, "max_pitch_deg": 35, "min_face_height_percent": 15}))
        assert repo.puts[-1].max_pitch_deg == 35 and repo.puts[-1].min_face_height_percent == 15 and repo.puts[-1].max_yaw_deg is None
        changed = {d["field"]: (d["old"], d["new"]) for r, d in audit.rows if d["event"] == "policy_changed"}
        assert changed["max_pitch_deg"] == (20, 35) and changed["min_face_height_percent"] == (20, 15)

    def test_a_limit_left_out_keeps_the_saved_value_and_null_goes_back_to_the_standard(self):
        """@tc TC-TEN06-020-P06"""
        service, repo, _ = make(StoredPolicy(PolicyValues(0.45, 90, 20, 0.8, max_pitch_deg=35, max_yaw_deg=30), "x", NOW))
        run(service.save(ADMIN, FOUR))
        assert repo.stored.values.max_pitch_deg == 35 and repo.stored.values.max_yaw_deg == 30
        run(service.save(ADMIN, {**FOUR, "max_pitch_deg": None}))
        assert repo.stored.values.max_pitch_deg is None and repo.stored.values.max_yaw_deg == 30

    @pytest.mark.parametrize(("field", "value"), [("max_pitch_deg", 46), ("max_pitch_deg", 4), ("min_face_height_percent", 61), ("max_centre_offset_percent", 9), ("max_yaw_deg", 35.5), ("max_roll_deg", True), ("max_yaw_deg", "30")])
    def test_a_limit_outside_its_range_or_of_the_wrong_kind_stops_the_whole_save_and_is_recorded(self, field, value):
        """@tc TC-TEN06-020-S01"""
        service, repo, audit = make()
        with pytest.raises(InvalidRequestException):
            run(service.save(ADMIN, {**FOUR, field: value}))
        assert repo.puts == [] and audit.rows[-1][1]["event"] == "policy_change_refused" and field in audit.rows[-1][1]["fields"]

    def test_the_pass_mark_floor_is_045_and_not_below(self):
        """@tc TC-API03-030-P04"""
        service, repo, _ = make()
        run(service.save(ADMIN, {**FOUR, "liveness_threshold": 0.45}))
        assert repo.stored.values.liveness_threshold == 0.45
        with pytest.raises(InvalidRequestException):
            run(service.save(ADMIN, {**FOUR, "liveness_threshold": 0.44}))

    def test_the_default_ranges_keep_the_old_upper_bounds(self):
        """@tc TC-TEN06-020-P07"""
        assert DEFAULT_RANGES.high.liveness_threshold == 0.95 and DEFAULT_RANGES.low.match_threshold == 0.30
