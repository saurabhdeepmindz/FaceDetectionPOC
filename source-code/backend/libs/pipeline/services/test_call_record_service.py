"""
@file     libs/pipeline/services/test_call_record_service.py
@module   Device API: call record
@description
  Tests of the call record.
  In plain words: one row per call; no image, template or name; replaced versions logged.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/test_call_record_service.py
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-03
"""

import asyncio

import pytest

from libs.pipeline import CallRecordService
from tests.security.helpers.memory_enrollment_kit import MemoryLog


class Usage:
    def __init__(self) -> None:
        self.calls = []

    async def count(self, tenant_id, count, photos=0, kind=None):
        self.calls.append((tenant_id, count))


def record(service, **extra):
    return asyncio.run(service.record("t1", "fdk_abc", "site-1", "enrolled", "req-1", {"total": 12.5}, **extra))


class TestCallRecord:
    """
    @class TestCallRecord
    @story US-API01-010
    @subtask ST-API01-010-BE-03
    In plain words: the tests of the call record.
    """

    def test_one_row_with_the_named_fields(self):
        """
        @tc TC-API01-010-J01
        @story US-API01-010
        """
        log, usage = MemoryLog(), Usage()
        row = record(CallRecordService(log, usage), gate_figures={"yaw": 1.0}, photos_count=2, is_test=True)
        assert log.rows == [row] and row.tenant_id == "t1" and row.key_prefix == "fdk_abc" and row.call == "enroll"
        assert (row.photos_count, row.is_test, row.gate_figures) == (2, True, {"yaw": 1.0})
        assert usage.calls == [("t1", False)]  # enrolment is not counted (Q-014)

    def test_unknown_details_are_left_behind(self):
        """
        @tc TC-API01-010-S01
        @story US-API01-010
        @owasp A09 AC-SEC-API-01-10
        """
        log = MemoryLog()
        row = record(CallRecordService(log), image="QUJD", template=[0.123456789], full_name="Asha Rao", embedding=[1], photos_count=1)
        text = str(list(row.__dict__.values()))
        for leak in ("QUJD", "Asha", "0.123456789", "embedding"):
            assert leak not in text
        assert not {"image", "template", "full_name", "embedding"} & set(row.__dict__)

    def test_replaced_versions_are_numbers_only(self):
        """
        @tc TC-API01-010-S02
        @story US-API01-010
        @owasp A09 AC-SEC-API-01-17
        """
        row = record(CallRecordService(MemoryLog()), old_version=1, new_version=2)
        assert (row.old_template_version, row.new_template_version) == (1, 2)
        assert CallRecordService.replacement_details(None, 2) == {}

    def test_write_failure_is_raised(self):
        """
        @tc -
        @story US-API01-010
        """
        with pytest.raises(RuntimeError):
            record(CallRecordService(MemoryLog(fail=True)))


class TestCallRecordObserver:
    def test_the_observer_gets_the_finished_call_and_its_failure_never_fails_the_call(self):
        """@tc TC-API06-003-P05"""
        seen = []
        log = MemoryLog()
        row = record(CallRecordService(log, Usage(), observer=lambda call, outcome, timings, code: seen.append((call, outcome, dict(timings), code))), call="verify")
        assert seen == [("verify", "enrolled", {"total": 12.5}, None)] and log.rows == [row]

        def broken(*_):
            raise RuntimeError("metrics down")

        log2 = MemoryLog()
        assert record(CallRecordService(log2, Usage(), observer=broken)) and len(log2.rows) == 1
