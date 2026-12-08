"""
@file     config/test_tenants.py
@module   Tenant administration
@description
  Tests of TenantSettings.
  In plain words: defaults and refusals.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-09
"""
import pytest

from config.tenants import SETTINGS, TenantSettings


class TestTenantSettings:
    def test_defaults(self):
        """@tc TC-PLT01-002-J02"""
        assert (SETTINGS.reason_min, SETTINGS.reason_max, SETTINGS.short_code_max, SETTINGS.usage_retention_months) == (10, 500, 8, 12)
        assert SETTINGS.region_values == ("ap-south-1",)

    def test_a_wrong_range_is_refused(self):
        """@tc TC-PLT01-002-P02"""
        for bad in ({"reason_min": 0}, {"reason_min": 20, "reason_max": 10}, {"short_code_max": 41}, {"usage_retention_months": 0},
                    {"region_values": ()}, {"rpm_range": (5, 1)}, {"allowance_range": (0, 9)}):
            with pytest.raises(ValueError):
                TenantSettings(**bad)

    def test_it_cannot_be_changed(self):
        """@tc TC-PLT01-002-P02"""
        with pytest.raises(AttributeError):
            SETTINGS.reason_min = 1
