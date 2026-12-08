"""
@file     tests/security/test_enroll_log_row.py
@module   Device API: call record
@description
  Security tests of the enrol log row, through the whole pipeline.
  In plain words: a call leaves one row, accepted or refused, with no image, template or name; a replaced face logs versions.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/test_enroll_log_row.py
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-03
"""

import asyncio

import pytest

from libs.common import TenantScope
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
    GateVerdict,
    PhotoRejectedException,
)
from tests.security.helpers.memory_enrollment_kit import (
    Embedder,
    FakeCommand,
    MemoryLog,
    OkDecoder,
    OkGate,
    OkLive,
    PolicyReader,
    build_service,
)


def pipeline(gate=None, live=None, log=None):
    store, _, _, _ = build_service()
    log = log or MemoryLog()
    capture = CaptureStageService(OkDecoder(), gate or OkGate(), live or OkLive())
    service = EnrollmentPipelineService(EnrolRequirementPolicy(PolicyReader()), capture, Embedder(), store, CallRecordService(log),
                                        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id), lambda: "req-9")
    return service, log


class TestEnrollLogRow:
    """
    @class TestEnrollLogRow
    @story US-API01-010
    @subtask ST-API01-010-BE-03
    In plain words: the security tests of the enrol log row.
    """

    @pytest.mark.security
    def test_s01_one_row_per_call_without_image_template_or_name(self):
        """
        @tc TC-API01-010-S01
        @story US-API01-010
        @owasp A09 AC-SEC-API-01-10
        """
        bad = GateVerdict(False, "TOO_BLURRY", "Blurred.", "Retake.")
        ok, log = pipeline()
        asyncio.run(ok.enroll(FakeCommand()))
        refused, log2 = pipeline(gate=OkGate(bad))
        with pytest.raises(PhotoRejectedException):
            asyncio.run(refused.enroll(FakeCommand()))
        assert [r.outcome for r in log.rows] == ["enrolled"] and [(r.outcome, r.reason_code) for r in log2.rows] == [("refused", "TOO_BLURRY")]
        for row in log.rows + log2.rows:
            text = str(list(row.__dict__.values()))
            for leak in ("QUJD", "REVG", "Asha", "0.5, 0.5"):
                assert leak not in text, leak
            assert row.request_id == "req-9" and row.key_prefix == "fdk_abc"

    @pytest.mark.security
    def test_s02_replaced_face_logs_old_and_new_version(self):
        """
        @tc TC-API01-010-S02
        @story US-API01-010
        @owasp A09 AC-SEC-API-01-17
        """
        service, log = pipeline()
        asyncio.run(service.enroll(FakeCommand()))
        asyncio.run(service.enroll(FakeCommand()))
        first, second = log.rows
        assert (first.old_template_version, first.new_template_version) == (None, None)
        assert (second.old_template_version, second.new_template_version) == (1, 2)
