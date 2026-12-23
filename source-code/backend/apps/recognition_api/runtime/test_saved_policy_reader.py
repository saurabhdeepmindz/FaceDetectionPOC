"""
@file     apps/recognition_api/runtime/test_saved_policy_reader.py
@module   Platform runtime
@description  The saved match values reach the checks: strictness, face size, head angle; 30-second keep; failure falls back to defaults.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-004
@subtask  ST-TEN06-001-BE-07
"""
import asyncio
import uuid

from apps.recognition_api.runtime.saved_policy_reader import SavedPolicyReader
from libs.pipeline import CaptureStageService, GateProfilePolicy, prepare_policy
from libs.policy import PolicyValues

TENANT = str(uuid.uuid4())


class Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


class Source:
    def __init__(self, values=PolicyValues(0.5, 120, 15, 0.85), fail=False) -> None:
        self.values, self.fail, self.calls = values, fail, 0

    async def __call__(self, tenant: uuid.UUID):
        self.calls += 1
        if self.fail:
            raise RuntimeError("database down")
        return self.values


def run(coro):
    return asyncio.run(coro)


class TestSavedPolicyReader:
    def test_before_any_load_the_platform_defaults_apply(self):
        """@tc TC-TEN06-004-P30"""
        reader = SavedPolicyReader(Source())
        assert reader.read(TENANT).threshold == 0.42 and reader.profile_for(TENANT) is None and reader.gate_limits(TENANT, None) == {}

    def test_saved_values_are_used_by_the_check_policy_gate_profile_and_inspect_limits(self):
        """@tc TC-TEN06-004-P31"""
        reader = SavedPolicyReader(Source())
        run(prepare_policy(reader, TENANT))
        policy = reader.read(TENANT)
        assert (policy.threshold, policy.min_face_px, policy.max_head_angle_deg) == (0.5, 120, 15)
        profile = reader.profile_for(TENANT)
        assert profile.min_face_height_px == 120 and profile.max_yaw == 15 and profile.max_pitch == 15 and profile.max_roll == 15
        assert reader.limits().read(TENANT, None) == {"min_height_px": 120.0, "max_yaw": 15.0, "max_pitch": 15.0}

    def test_one_database_read_in_30_seconds_then_a_new_read(self):
        """@tc TC-TEN06-004-P32"""
        clock, source = Clock(), Source()
        reader = SavedPolicyReader(source, clock=clock)
        run(reader.prepare(TENANT))
        clock.now += 29
        run(reader.prepare(TENANT))
        assert source.calls == 1
        source.values = PolicyValues(0.35, 80, 25, 0.85)
        clock.now += 2
        run(reader.prepare(TENANT))
        assert source.calls == 2 and reader.read(TENANT).threshold == 0.35

    def test_a_failed_read_never_stops_a_check(self):
        """@tc TC-TEN06-004-S30"""
        reader = SavedPolicyReader(Source(fail=True))
        run(reader.prepare(TENANT))
        assert reader.read(TENANT).threshold == 0.42

    def test_a_failed_refresh_keeps_the_last_values(self):
        """@tc TC-TEN06-004-S31"""
        clock, source = Clock(), Source()
        reader = SavedPolicyReader(source, clock=clock)
        run(reader.prepare(TENANT))
        source.fail, clock.now = True, clock.now + 31
        run(reader.prepare(TENANT))
        assert reader.read(TENANT).threshold == 0.5

    def test_tenants_are_kept_apart(self):
        """@tc TC-TEN06-004-S32"""
        reader = SavedPolicyReader(Source())
        run(reader.prepare(TENANT))
        assert reader.read(str(uuid.uuid4())).threshold == 0.42


class GroupSource:
    def __init__(self, groups=None, fail=False) -> None:
        self.groups, self.fail, self.calls = groups or {}, fail, 0

    async def __call__(self, tenant: uuid.UUID):
        self.calls += 1
        if self.fail:
            raise RuntimeError("database down")
        return self.groups


class TestGroupGateLimits:
    def test_a_group_limit_sits_on_top_of_the_tenant_values_and_other_groups_are_untouched(self):
        """@tc TC-API04-003-P03"""
        reader = SavedPolicyReader(Source(), group_limits_for=GroupSource({"gate-a": {"max_yaw": 30.0, "min_height_px": 100.0}}))
        run(prepare_policy(reader, TENANT))
        assert reader.limits().read(TENANT, "gate-a") == {"min_height_px": 100.0, "max_yaw": 30.0, "max_pitch": 15.0}
        assert reader.limits().read(TENANT, "gate-b") == {"min_height_px": 120.0, "max_yaw": 15.0, "max_pitch": 15.0}
        assert reader.limits().read(TENANT, None) == {"min_height_px": 120.0, "max_yaw": 15.0, "max_pitch": 15.0}

    def test_one_group_read_in_30_seconds_and_a_failed_read_keeps_the_last_limits(self):
        """@tc TC-API04-003-P04"""
        clock, groups = Clock(), GroupSource({"g": {"max_yaw": 30.0}})
        reader = SavedPolicyReader(Source(), clock=clock, group_limits_for=groups)
        run(prepare_policy(reader, TENANT))
        run(prepare_policy(reader, TENANT))
        assert groups.calls == 1
        clock.now += 31
        groups.fail = True
        run(prepare_policy(reader, TENANT))
        assert reader.limits().read(TENANT, "g")["max_yaw"] == 30.0

    def test_a_failed_first_read_never_stops_a_check(self):
        """@tc TC-API04-003-F01"""
        reader = SavedPolicyReader(Source(), group_limits_for=GroupSource(fail=True))
        run(prepare_policy(reader, TENANT))
        assert reader.limits().read(TENANT, "g") == {"min_height_px": 120.0, "max_yaw": 15.0, "max_pitch": 15.0}


class TestGateProfileWithSavedValues:
    def test_defaults_keep_the_platform_profile(self):
        """@tc TC-TEN06-003-P30"""
        policy = GateProfilePolicy()
        assert policy.with_saved(None, None) == policy.enrol_profile()
        assert policy.with_saved(80, 25) == policy.enrol_profile()

    def test_a_wide_angle_never_loosens_pitch_and_roll(self):
        """@tc TC-TEN06-003-S30"""
        profile = GateProfilePolicy().with_saved(None, 45)
        assert profile.max_yaw == 45 and profile.max_pitch == 20 and profile.max_roll == 20


class TestCaptureStageProfile:
    def test_the_tenant_profile_goes_to_the_gate(self):
        """@tc TC-TEN06-003-P31"""
        seen = []

        class Gate:
            def assess(self, images, profile):
                seen.append(profile)
                raise StopIteration

        class Decoder:
            def decode(self, data):
                return object()

        capture = CaptureStageService(Decoder(), Gate(), object(), profile_for=lambda t: GateProfilePolicy().with_saved(150, 10))
        try:
            capture.run(TENANT, ["aGk="], None, None, False)
        except StopIteration:
            pass
        assert seen[0].min_face_height_px == 150 and seen[0].max_yaw == 10


class TestGroupLimitsInTheLiveCheck:
    """R125: the capture gate of enrol, verify and identify reads the limits of the call's group."""

    def test_the_reader_names_the_group_limits_as_gate_profile_fields(self):
        """@tc TC-API04-003-P05"""
        reader = SavedPolicyReader(Source(), group_limits_for=GroupSource({"gate-a": {"max_yaw": 30.0, "min_height_px": 100.0, "min_height_pct": 10.0, "dominance_ratio": 2.0, "min_confidence": 0.8}}))
        run(prepare_policy(reader, TENANT))
        assert reader.profile_overrides(TENANT, "gate-a") == {"max_yaw": 30.0, "min_face_height_px": 100, "min_face_height_pct": 10.0}
        assert reader.profile_overrides(TENANT, "gate-b") == {} and reader.profile_overrides(TENANT, None) == {}

    def _gate_seen(self, group_id, overrides):
        seen = []

        class Gate:
            def assess(self, images, profile):
                seen.append(profile)
                raise StopIteration

        class Decoder:
            def decode(self, data):
                return object()

        capture = CaptureStageService(Decoder(), Gate(), object(), profile_for=lambda t: GateProfilePolicy().with_saved(150, 10),
                                      group_overrides_for=lambda t, g: overrides.get(g, {}))
        try:
            capture.run(TENANT, ["aGk="], None, None, False, group_id=group_id)
        except StopIteration:
            pass
        return seen[0]

    def test_the_gate_uses_the_group_limit_on_top_of_the_tenant_profile(self):
        """@tc TC-API04-003-P06"""
        profile = self._gate_seen("gate-a", {"gate-a": {"max_yaw": 30.0, "min_face_height_px": 100}})
        assert profile.max_yaw == 30.0 and profile.min_face_height_px == 100 and profile.max_pitch == 10  # what the group did not set stays the tenant's

    def test_another_group_or_no_group_keeps_the_tenant_profile(self):
        """@tc TC-API04-003-S03"""
        for group in ("gate-b", None):
            profile = self._gate_seen(group, {"gate-a": {"max_yaw": 30.0}})
            assert profile.max_yaw == 10 and profile.min_face_height_px == 150


class TestSavedPassMark:
    def test_the_saved_pass_mark_is_given_and_none_before_a_load(self):
        """@tc TC-TEN06-004-P54"""
        reader = SavedPolicyReader(Source(PolicyValues(0.42, 80, 25, 0.75)))
        assert reader.pass_mark_for(TENANT) is None
        run(prepare_policy(reader, TENANT))
        assert reader.pass_mark_for(TENANT) == 0.75

    def test_the_capture_stage_hands_the_pass_mark_to_the_live_person_check_only_when_there_is_one(self):
        """@tc TC-TEN06-004-P55"""
        calls = []

        class Live:
            def check(self, images, tier, **kwargs):
                calls.append(kwargs)
                from libs.pipeline import LiveVerdict

                return LiveVerdict(is_live=True, tier=tier)

        class Gate:
            def assess(self, images, profile):
                from libs.pipeline.ports.presence_gate_port import GateVerdict

                return GateVerdict(True, 0, figures={})

        class Decoder:
            def decode(self, data):
                return object()

        for mark in (0.75, None):
            CaptureStageService(Decoder(), Gate(), Live(), pass_mark_for=lambda t, m=mark: m).run(TENANT, ["aGk=", "aGk="], None, None, True)
        assert calls == [{"pass_mark": 0.75}, {}]


class TestTenantGateLimits:
    """R133: the five limits a tenant may hold sit between the platform standard and the group's own limits."""

    SET = PolicyValues(0.5, 80, 25, 0.5, min_face_height_percent=15, max_centre_offset_percent=35, max_yaw_deg=35, max_pitch_deg=35, max_roll_deg=25)

    def test_a_saved_limit_loosens_the_gate_profile_and_the_rest_keeps_the_standard(self):
        """@tc TC-API04-005-P01"""
        profile = GateProfilePolicy().with_saved(None, None, {"max_pitch_deg": 35, "min_face_height_percent": 15})
        standard = GateProfilePolicy().enrol_profile()
        assert profile.max_pitch == 35 and profile.min_face_height_pct == 15
        assert (profile.max_yaw, profile.max_roll, profile.max_center_offset_pct, profile.min_face_height_px) == (standard.max_yaw, standard.max_roll, standard.max_center_offset_pct, standard.min_face_height_px)

    def test_a_per_axis_limit_overrides_the_single_head_angle_and_may_loosen_it(self):
        """@tc TC-API04-005-P02"""
        profile = GateProfilePolicy().with_saved(None, 15, {"max_pitch_deg": 35})
        assert (profile.max_yaw, profile.max_pitch, profile.max_roll) == (15, 35, 15)

    def test_no_saved_limit_gives_the_behaviour_of_before(self):
        """@tc TC-API04-005-P03"""
        policy = GateProfilePolicy()
        assert policy.with_saved(80, 25, {}) == policy.with_saved(80, 25) == policy.enrol_profile()

    def test_the_reader_gives_the_gate_the_saved_limits_and_the_frame_guide_too(self):
        """@tc TC-API04-005-P04"""
        reader = SavedPolicyReader(Source(self.SET))
        run(prepare_policy(reader, TENANT))
        p = reader.profile_for(TENANT)
        assert (p.min_face_height_pct, p.max_center_offset_pct, p.max_yaw, p.max_pitch, p.max_roll) == (15, 35, 35, 35, 25)
        assert reader.limits().read(TENANT, None) == {"min_height_px": 80.0, "max_yaw": 35.0, "max_pitch": 35.0, "max_roll": 25.0, "min_height_pct": 15.0, "max_centre_offset_pct": 35.0}

    def test_a_group_limit_still_wins_over_the_tenant_limit(self):
        """@tc TC-API04-005-P05"""
        reader = SavedPolicyReader(Source(self.SET), group_limits_for=GroupSource({"g1": {"max_pitch": 28.0}}))
        run(prepare_policy(reader, TENANT))
        assert reader.limits().read(TENANT, "g1")["max_pitch"] == 28.0 and reader.limits().read(TENANT, "other")["max_pitch"] == 35.0
        assert reader.profile_overrides(TENANT, "g1") == {"max_pitch": 28.0}

    def test_the_limits_set_by_one_tenant_never_reach_another(self):
        """@tc TC-API04-005-S01"""
        reader = SavedPolicyReader(Source(self.SET))
        run(prepare_policy(reader, TENANT))
        other = str(uuid.uuid4())
        assert reader.profile_for(other) is None and reader.gate_limits(other, None) == {}
