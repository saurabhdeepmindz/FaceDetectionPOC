"""
@file     libs/policy/services/test_policy_service.py
@module   Match policy
@description  Tests of the policy read, save, ranges, change record and the roles.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-002-BE-07
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.policy import DEFAULT_VALUES, PolicyService, PolicyValues, StoredPolicy

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)
GOOD = {"match_threshold": 0.45, "min_face_px": 90, "max_head_angle_deg": 20, "liveness_threshold": 0.8}


class FakeUnit:
    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


class FakeRepo:
    def __init__(self, stored=None):
        self.stored, self.puts = stored, []

    def __call__(self, session):
        return self

    async def get(self, tenant):
        return self.stored

    async def put(self, tenant, values, by):
        self.puts.append((tenant, values, by))
        self.stored = StoredPolicy(values, by, NOW)


class FakeAudit:
    def __init__(self):
        self.rows = []

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        self.rows.append((actor, target, result, tenant_id, details))


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(kind="user", subject_id="u-1", tenant_id=tenant, role=role)


def make(stored=None):
    repo, audit = FakeRepo(stored), FakeAudit()
    return PolicyService(FakeUnit(), repo, audit), repo, audit


def run(c):
    return asyncio.run(c)


class TestRead:
    def test_a_tenant_that_never_saved_reads_the_defaults_with_their_ranges(self):
        """@tc TC-TEN06-001-P01"""
        svc, _, _ = make()
        r = run(svc.read(actor()))
        assert r["is_default"] is True and r["last_change"] is None
        assert r["policy"] == {"match_threshold": 0.42, "min_face_px": 80, "max_head_angle_deg": 25, "liveness_threshold": 0.58, "min_face_height_percent": 20, "max_centre_offset_percent": 25, "max_yaw_deg": 25, "max_pitch_deg": 20, "max_roll_deg": 20} == r["defaults"]  # R133: nine values
        assert r["ranges"]["match_threshold"] == {"min": 0.3, "max": 0.6}
        assert svc._unit.scopes[0].tenant_id == TENANT

    def test_a_saved_row_is_read_with_who_and_when(self):
        """@tc TC-TEN06-001-P02"""
        svc, _, _ = make(StoredPolicy(PolicyValues(0.5, 100, 30, 0.9), "u-9", NOW))
        r = run(svc.read(actor()))
        assert r["is_default"] is False and r["policy"]["match_threshold"] == 0.5 and r["last_change"] == {"by": "u-9", "at": NOW.isoformat()}

    def test_a_viewer_a_platform_person_and_no_tenant_are_403(self):
        """@tc TC-TEN06-001-S01"""
        svc, repo, _ = make()
        for who in (actor(RoleCode.VIEWER), actor(RoleCode.PLATFORM_SUPER_ADMIN, None), actor(RoleCode.PLATFORM_SUPPORT, None), actor(RoleCode.TENANT_ADMIN, None), actor(RoleCode.TENANT_ADMIN, "x")):
            with pytest.raises(ForbiddenException):
                run(svc.read(who))
            with pytest.raises(ForbiddenException):
                run(svc.save(who, GOOD))
        assert repo.puts == []


class TestSave:
    def test_a_save_inside_the_ranges_is_stored_and_each_changed_value_is_recorded_old_and_new(self):
        """@tc TC-TEN06-002-P01"""
        svc, repo, audit = make()
        r = run(svc.save(actor(), GOOD))
        assert r["changed"] == ["match_threshold", "min_face_px", "max_head_angle_deg", "liveness_threshold"] and r["policy"]["min_face_px"] == 90 and r["is_default"] is False
        assert repo.puts[0][2] == "u-1"
        assert [(d["event"], d["field"], d["old"], d["new"]) for *_, d in audit.rows][0] == ("policy_changed", "match_threshold", 0.42, 0.45)
        assert len(audit.rows) == 4 and all(row[2] == "success" and row[3] == uuid.UUID(TENANT) for row in audit.rows)

    def test_a_save_that_changes_nothing_writes_and_records_nothing(self):
        """@tc TC-TEN06-002-P02"""
        svc, repo, audit = make(StoredPolicy(PolicyValues(**GOOD), "u-9", NOW))
        r = run(svc.save(actor(), GOOD))
        assert r["changed"] == [] and repo.puts == [] and audit.rows == []

    def test_only_the_changed_field_is_recorded(self):
        """@tc TC-TEN06-004-P01"""
        svc, _, audit = make(StoredPolicy(PolicyValues(**GOOD), "u-9", NOW))
        run(svc.save(actor(), {**GOOD, "min_face_px": 120}))
        assert [d["field"] for *_, d in audit.rows] == ["min_face_px"]

    def test_the_decimals_are_rounded_and_the_whole_fields_stay_whole(self):
        """@tc TC-TEN06-002-P03"""
        svc, repo, _ = make()
        run(svc.save(actor(), {**GOOD, "match_threshold": 0.4549, "min_face_px": 90.0, "max_head_angle_deg": 20}))
        assert repo.puts[0][1] == PolicyValues(0.45, 90, 20, 0.8)

    @pytest.mark.parametrize("field,value,reason", [
        ("match_threshold", 0.72, "out_of_range"), ("match_threshold", 0.29, "out_of_range"), ("min_face_px", 39, "out_of_range"), ("min_face_px", 90.5, "invalid"),
        ("max_head_angle_deg", 46, "out_of_range"), ("liveness_threshold", 0.96, "out_of_range"), ("liveness_threshold", True, "invalid"),
        ("match_threshold", float("nan"), "invalid"), ("match_threshold", float("inf"), "invalid"), ("min_face_px", "90", "invalid"), ("min_face_px", None, "invalid"),
    ])
    def test_a_value_outside_its_range_or_not_a_number_is_400_nothing_is_stored_and_the_refusal_is_recorded(self, field, value, reason):
        """@tc TC-TEN06-003-N01"""
        svc, repo, audit = make()
        with pytest.raises(InvalidRequestException):
            run(svc.save(actor(), {**GOOD, field: value}))
        assert repo.puts == []
        (row,) = audit.rows
        assert row[2] == "refused" and row[4]["event"] == "policy_change_refused" and row[4]["fields"] == [field] and row[4]["reasons"] == [reason]

    def test_a_missing_field_is_refused(self):
        """@tc TC-TEN06-003-N02"""
        svc, repo, _ = make()
        with pytest.raises(InvalidRequestException):
            run(svc.save(actor(), {"match_threshold": 0.4}))
        assert repo.puts == []


class TestChecksRead:
    def test_a_check_reads_the_saved_values_or_the_defaults_for_its_tenant(self):
        """@tc TC-TEN06-013-P01"""
        svc, _, _ = make()
        assert run(svc.values_for_checks(uuid.UUID(TENANT))) == DEFAULT_VALUES
        run(svc.save(actor(), GOOD))
        assert run(svc.values_for_checks(uuid.UUID(TENANT))) == PolicyValues(**GOOD)
        assert svc._unit.scopes[-1].tenant_id == TENANT
