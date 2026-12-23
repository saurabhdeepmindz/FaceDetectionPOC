"""
@file     libs/parameters/policies/test_tenant_gate_parameters.py
@module   Parameters
@description
  Tests of the five gate-limit parameters and the lower live-person floor in the catalogue.
  In plain words: the entries exist with the standard values as defaults, their ranges equal the group-limit ranges, and a tenant may go either way inside them.
@author   Project team
@version  0.1.0
@status   built
@story    US-PLT05-021, US-API03-005
@subtask  ST-PLT05-021-BE-01
"""
from libs.parameters import BY_KEY, CATALOGUE, ParameterCataloguePolicy
from libs.presence_gate import GateLimitRangePolicy

GATE = {
    "min_face_height_percent": ("min_height_pct", 20),
    "max_centre_offset_percent": ("max_centre_offset_pct", 25),
    "max_yaw_deg": ("max_yaw", 25),
    "max_pitch_deg": ("max_pitch", 20),
    "max_roll_deg": ("max_roll", 20),
}


class TestGateParameters:
    def test_the_five_entries_exist_with_the_standard_value_as_default(self):
        """@tc TC-PLT05-021-P01"""
        for key, (_, default) in GATE.items():
            assert BY_KEY[key].default == default and BY_KEY[key].safe is None

    def test_no_key_ends_in_pct_so_the_console_never_divides_it(self):
        """@tc TC-PLT05-021-P02"""
        assert all(not k.endswith("_pct") for k in GATE)

    def test_the_ranges_equal_the_group_limit_ranges(self):
        """@tc TC-PLT05-021-P03"""
        for key, (name, _) in GATE.items():
            lo, hi = GateLimitRangePolicy.as_dict()[name]["min"], GateLimitRangePolicy.as_dict()[name]["max"]
            assert (BY_KEY[key].low, BY_KEY[key].high) == (int(lo), int(hi))

    def test_a_tenant_may_go_either_way_inside_the_range_and_not_outside(self):
        """@tc TC-PLT05-021-P04"""
        p = BY_KEY["max_pitch_deg"]
        assert [ParameterCataloguePolicy.check(p, v) for v in (4, 5, 35, 45, 46, 35.0, True)] == ["range", None, None, None, "range", "type", "type"]

    def test_the_live_person_pass_mark_may_go_down_to_the_floor(self):
        """@tc TC-API03-005-P03"""
        p = BY_KEY["liveness_threshold_pct"]
        assert (p.low, p.default, p.high) == (45, 58, 95)
        assert ParameterCataloguePolicy.check(p, 45) is None and ParameterCataloguePolicy.check(p, 44) == "range"

    def test_the_catalogue_has_twelve_entries(self):
        """@tc TC-PLT05-021-P05"""
        assert len(CATALOGUE) == 12
