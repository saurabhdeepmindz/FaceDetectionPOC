"""
@file     libs/pipeline/services/test_call_counting.py
@module   Tenant usage
@description  Tests of which calls count as one check (CD-17).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-03
"""
from types import SimpleNamespace

import pytest

from libs.pipeline.services.call_record_service import CallRecordService


def row(call, outcome, photos=1):
    return SimpleNamespace(call=call, outcome=outcome, photos_count=photos)


class TestIsCounted:
    @pytest.mark.parametrize("call", ["verify", "identify"])
    @pytest.mark.parametrize("outcome", ["matched", "not_matched"])
    def test_a_comparison_counts_one_check_and_its_photos(self, call, outcome):
        """@tc TC-TEN08-001-P07"""
        assert CallRecordService.is_counted(row(call, outcome, 3)) == (True, 3)

    @pytest.mark.parametrize("call,outcome", [("enroll", "enrolled"), ("verify", "refused"), ("identify", "replayed"), ("verify", "failed"), ("liveness", "matched"), ("verify", "")])
    def test_enrolment_refused_replayed_and_failed_calls_count_nothing(self, call, outcome):
        """@tc TC-TEN08-001-N01"""
        assert CallRecordService.is_counted(row(call, outcome, 2)) == (False, 0)

    def test_a_missing_photo_count_is_zero(self):
        """@tc TC-TEN08-001-N02"""
        assert CallRecordService.is_counted(row("verify", "matched", None)) == (True, 0)


class TestUsageKind:
    @pytest.mark.parametrize("call,outcome,reason,kind", [
        ("verify", "matched", None, "matched"), ("identify", "not_matched", None, "not_matched"), ("verify", "refused", "FACE_TOO_SMALL", "refused"),
        ("identify", "refused", "SPOOF_DETECTED_PASSIVE_PAD", "spoof"), ("verify", "refused", "ir_flat_surface_spoof", "spoof"),
        ("verify", "failed", None, None), ("enroll", "refused", "X", None), ("liveness", "refused", "SPOOF_X", None),
    ])
    def test_what_a_call_ended_in(self, call, outcome, reason, kind):
        """@tc TC-PLT03-001-P01"""
        r = SimpleNamespace(call=call, outcome=outcome, reason_code=reason, photos_count=1)
        assert CallRecordService.usage_kind(r) == kind
