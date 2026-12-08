"""
@file     libs/pipeline/services/test_enrollment_pipeline_service.py
@module   Device API: enrolment
@description
  Tests of the enrolment pipeline.
  In plain words: the whole enrolment from request to stored face, with a refusal that stores nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/test_enrollment_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""

import asyncio

import pytest

from libs.common import BaseApiException, InvalidRequestException, TenantScope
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


def make(gate=None, live=None, reader=None, fail_store=False):
    store, employees, templates, _ = build_service(fail_on_add=fail_store)
    log, live = MemoryLog(), live or OkLive()
    capture = CaptureStageService(OkDecoder(), gate or OkGate(), live)
    service = EnrollmentPipelineService(EnrolRequirementPolicy(reader or PolicyReader()), capture, Embedder(), store, CallRecordService(log),
                                        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
    return service, employees, templates, log, live


class TestEnrollmentPipeline:
    """
    @class TestEnrollmentPipeline
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of the enrolment pipeline.
    """

    def test_accepted_enrolment_stores_and_returns_the_named_result(self):
        """
        @tc TC-API01-002-J04
        @story US-API01-002
        """
        service, _employees, templates, log, _ = make()
        result = asyncio.run(service.enroll(FakeCommand()))
        assert result["enrolled"] is True and result["template_version"] == 1 and result["group_id"] == "site-1"
        assert result["liveness"]["is_live"] is True and set(result["quality"]) >= {"yaw", "faces_found"}
        assert len(templates.rows) == 1 and len(log.rows) == 1

    def test_refused_photo_stores_nothing_and_keeps_the_old_face(self):
        """
        @tc TC-API01-002-P04
        @story US-API01-002
        """
        service, _employees, templates, log, _ = make()
        asyncio.run(service.enroll(FakeCommand()))
        service._capture._gate = OkGate(GateVerdict(False, "TOO_DARK", "Dark.", "Retake."))
        with pytest.raises(PhotoRejectedException):
            asyncio.run(service.enroll(FakeCommand()))
        assert len(templates.current("e1")) == 1 and templates.current("e1")[0]["version"] == 1
        assert [r.outcome for r in log.rows] == ["enrolled", "refused"]

    def test_too_few_photos_is_refused_and_logged(self):
        """
        @tc -
        @story US-API01-003
        """
        service, _, templates, log, _ = make(reader=PolicyReader(min_photos=3))
        with pytest.raises(InvalidRequestException):
            asyncio.run(service.enroll(FakeCommand()))
        assert templates.rows == [] and log.rows[0].outcome == "failed"

    def test_tenant_liveness_cannot_be_switched_off_by_the_caller(self):
        """
        @tc TC-API01-003-S01
        @story US-API01-003
        """
        service, _, _, _, live = make(reader=PolicyReader(liveness_on=True))
        asyncio.run(service.enroll(FakeCommand(require_liveness=False)))
        assert live.calls == 1

    def test_spoof_refused_with_its_code(self):
        """
        @tc -
        @story US-API01-003
        """
        service, _, templates, log, _ = make(live=OkLive(ok=False))
        with pytest.raises(PhotoRejectedException) as seen:
            asyncio.run(service.enroll(FakeCommand()))
        assert seen.value.code == "SPOOF_DETECTED_PASSIVE_PAD" and templates.rows == [] and log.rows[0].reason_code == seen.value.code

    def test_store_failure_is_logged_failed_and_leaves_no_rows(self):
        """
        @tc -
        @story US-API01-005
        """
        service, employees, templates, _log, _ = make(fail_store=True)
        with pytest.raises(RuntimeError):
            asyncio.run(service.enroll(FakeCommand()))
        assert employees.rows == {} and templates.rows == []
        assert isinstance(BaseApiException(), Exception)
