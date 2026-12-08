"""
@file     libs/tenants/policies/test_allowance_warning_policy.py
@module   Tenant limits
@description
  Tests of the 80 per cent rule.
  In plain words: whole-number maths, exactly at the line.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-03
"""
import pytest

from libs.tenants import AllowanceWarningPolicy


class TestAllowanceWarningPolicy:
    def test_the_line_is_exactly_80_percent(self):
        """@tc TC-PLT02-008-J02"""
        p = AllowanceWarningPolicy()
        assert not p.is_due(799, 1000) and p.is_due(800, 1000) and p.is_due(1000, 1000) and p.is_due(5000, 1000)

    def test_small_allowances_do_not_round_the_line(self):
        """@tc TC-PLT02-008-J02"""
        p = AllowanceWarningPolicy()
        assert not p.is_due(3, 5) and p.is_due(4, 5) and not p.is_due(0, 1) and p.is_due(1, 1)

    def test_an_allowance_of_zero_or_less_never_warns(self):
        """@tc TC-PLT02-008-E01"""
        assert not AllowanceWarningPolicy().is_due(10, 0) and not AllowanceWarningPolicy().is_due(10, -5)

    def test_percent_is_whole_and_not_capped(self):
        """@tc TC-PLT02-008-J03"""
        assert AllowanceWarningPolicy.percent(799, 1000) == 79 and AllowanceWarningPolicy.percent(2500, 1000) == 250 and AllowanceWarningPolicy.percent(5, 0) == 0

    @pytest.mark.parametrize("bad", [0, 101, -1, True, 80.5, "80"])
    def test_a_bad_line_is_refused(self, bad):
        """@tc TC-PLT02-008-E02"""
        with pytest.raises(ValueError):
            AllowanceWarningPolicy(bad)
