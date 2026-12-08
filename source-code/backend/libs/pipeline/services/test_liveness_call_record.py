"""
@file     libs/pipeline/services/test_liveness_call_record.py
@module   Device API: live person
@description
  Tests of the log row of the standalone live-person call.
  In plain words: one row for every call; a refusal is logged and raised again; no image in the row.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/test_liveness_call_record.py
@lld-synced v0.1
@status   built
@story    US-API03-008
@subtask  ST-API03-008-BE-02
@contract C-API03-01
"""

import asyncio
import base64

import pytest

from libs.common import ServiceUnavailableException
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    GateVerdict,
    LivenessOnlyPipelineService,
    PhotoRejectedException,
)
from tests.security.helpers.memory_enrollment_kit import MemoryLog, OkDecoder, OkGate, OkLive

PHOTO = base64.b64encode(b"abc").decode()


def service(live=None, gate=None, log=None, records=True):
    capture = CaptureStageService(OkDecoder(), gate or OkGate(), live or OkLive())
    return LivenessOnlyPipelineService(capture, None, CallRecordService(log) if records else None)


def run(svc, photos=(PHOTO, PHOTO)):
    return asyncio.run(svc.run_recorded("t1", "fdk_abc", "req-1", list(photos), None, None))


class TestLivenessCallRecord:
    """
    @class TestLivenessCallRecord
    @story US-API03-008
    @subtask ST-API03-008-BE-02
    In plain words: the tests of the log row of the standalone call.
    """

    def test_one_row_for_a_live_call(self):
        """
        @tc TC-API03-008-J01
        @story US-API03-008
        """
        log = MemoryLog()
        seen = run(service(log=log))
        row = log.rows[0]
        assert seen["is_live"] and len(log.rows) == 1
        assert (row.call, row.outcome, row.tenant_id, row.key_prefix, row.request_id, row.photos_count) == ("liveness", "live", "t1", "fdk_abc", "req-1", 2)
        assert PHOTO not in repr(row)

    def test_a_refusal_is_logged_with_its_code_and_raised_again(self):
        """
        @tc TC-API03-008-P01
        @story US-API03-008
        """
        log = MemoryLog()
        with pytest.raises(PhotoRejectedException) as seen:
            run(service(live=OkLive(ok=False), log=log))
        row = log.rows[0]
        assert row.outcome == "refused" and row.reason_code == seen.value.code
        gate_fail = GateVerdict(False, "TOO_BLURRY", "Blurred.", "Retake.")
        log2 = MemoryLog()
        with pytest.raises(PhotoRejectedException):
            run(service(gate=OkGate(gate_fail), log=log2))
        assert log2.rows[0].reason_code == "TOO_BLURRY"

    def test_no_log_installed_fails_closed_and_nothing_runs(self):
        """
        @tc TC-API03-008-S01
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-10
        """
        live = OkLive()
        with pytest.raises(ServiceUnavailableException):
            run(service(live=live, records=False))
        assert live.calls == 0

    def test_repeated_spoof_refusals_raise_one_alert_and_the_refusal_stays(self):
        """
        @tc TC-API03-008-S02
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-18
        """
        from libs.cache import InMemoryCacheStore
        from libs.liveness import SpoofAttemptService

        alerts = []
        spoof = SpoofAttemptService(InMemoryCacheStore(), lambda t, k, n: alerts.append((t, k, n)))
        capture = CaptureStageService(OkDecoder(), OkGate(), OkLive(ok=False))
        svc = LivenessOnlyPipelineService(capture, None, CallRecordService(MemoryLog()), spoof)
        for _ in range(6):
            with pytest.raises(PhotoRejectedException):
                run(svc)
        assert alerts == [("t1", "fdk_abc", 5)]
        gate_fail = GateVerdict(False, "TOO_BLURRY", "Blurred.", "Retake.")
        svc2 = LivenessOnlyPipelineService(CaptureStageService(OkDecoder(), OkGate(gate_fail), OkLive()), None, CallRecordService(MemoryLog()), spoof)
        for _ in range(6):
            with pytest.raises(PhotoRejectedException):
                run(svc2)
        assert len(alerts) == 1
