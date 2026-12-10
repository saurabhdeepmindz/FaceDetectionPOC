"""
@file     libs/recognition/services/test_duplicate_face_service.py
@module   Device API: enrolment
@description
  Tests of the duplicate-face check: the service, the query it sends, the settings and the enrolment pipeline that uses it.
  In plain words: a face that belongs to someone else is refused, a new photo of the same person is not, and the check can be switched off.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.2.md
@pseudo-source none (R105)
@lld-synced v0.2
@status   built
@story    US-API01-016
@subtask  ST-API01-016-BE-02
"""
import asyncio

import pytest

from config.recognition import RecognitionSettings
from libs.common import RejectionReplyPolicy, TenantScope
from libs.common.enums.rejection_code_enum import RejectionCode
from libs.pipeline import CallRecordService, CaptureStageService, EnrollmentPipelineService, EnrolRequirementPolicy, PhotoRejectedException
from libs.recognition import Candidate, DatabaseVectorSearchRepository, DuplicateFaceService
from tests.security.helpers.memory_enrollment_kit import Embedder, FakeCommand, MemoryLog, OkDecoder, OkGate, OkLive, PolicyReader, build_service

SCOPE = TenantScope.for_tenant("tenant-a", "k1")
VECTOR = (0.1, 0.2, 0.3)


class Uow:
    async def run(self, scope, steps):
        for step in steps:
            await step(object())


class Search:
    """A search whose `nearest_other` answers with a set similarity and records what it was asked."""

    def __init__(self, similarity=None):
        self.similarity, self.asked = similarity, []

    async def nearest_other(self, session, scope, group_id, external_user_id, vector):
        self.asked.append((scope.tenant_id, group_id, external_user_id, vector))
        return None if self.similarity is None else Candidate("emp-9", "other-user", self.similarity)


def service(similarity, **settings):
    return DuplicateFaceService(Uow(), Search(similarity), RecognitionSettings(**settings))


class TestDuplicateFaceService:
    def test_a_close_face_of_another_employee_is_a_duplicate(self):
        """@tc TC-API01-016-P01"""
        assert asyncio.run(service(0.60).is_duplicate(SCOPE, "g1", "e1", VECTOR)) is True

    def test_a_face_exactly_on_the_threshold_is_a_duplicate_and_one_just_under_is_not(self):
        """@tc TC-API01-016-P02"""
        assert asyncio.run(service(0.52).is_duplicate(SCOPE, "g1", "e1", VECTOR)) is True
        assert asyncio.run(service(0.519).is_duplicate(SCOPE, "g1", "e1", VECTOR)) is False

    def test_no_other_face_is_not_a_duplicate(self):
        """@tc TC-API01-016-P03"""
        assert asyncio.run(service(None).is_duplicate(SCOPE, "g1", "e1", VECTOR)) is False

    def test_the_tenant_group_and_employee_are_sent_to_the_search(self):
        """@tc TC-API01-016-S01"""
        svc = service(0.9)
        asyncio.run(svc.is_duplicate(SCOPE, "g1", "e1", VECTOR))
        assert svc._search.asked == [("tenant-a", "g1", "e1", VECTOR)]

    def test_the_check_can_be_switched_off_and_then_asks_nothing(self):
        """@tc TC-API01-016-P04"""
        svc = service(0.99, duplicate_check_enabled=False)
        assert asyncio.run(svc.is_duplicate(SCOPE, "g1", "e1", VECTOR)) is False and svc._search.asked == []

    def test_the_threshold_can_be_changed_but_never_below_the_match_threshold(self):
        """@tc TC-API01-016-S02"""
        assert asyncio.run(service(0.60, duplicate_threshold=0.70).is_duplicate(SCOPE, "g1", "e1", VECTOR)) is False
        with pytest.raises(ValueError):
            RecognitionSettings(duplicate_threshold=0.30)
        assert RecognitionSettings().duplicate_threshold == 0.52 and RecognitionSettings().duplicate_check_enabled is True


class Result:
    def __init__(self, rows):
        self.rows = rows

    def first(self):
        return self.rows[0] if self.rows else None


class Session:
    def __init__(self, rows=()):
        self.rows, self.sent = list(rows), []

    async def execute(self, statement, params=None):
        self.sent.append((str(statement), params or {}))
        return Result(self.rows)


class TestNearestOtherQuery:
    def test_the_query_is_bound_to_the_tenant_leaves_out_the_same_employee_and_returns_no_vector(self):
        """@tc TC-API01-016-S03"""
        session = Session([("emp-2", "other", 0.71)])
        found = asyncio.run(DatabaseVectorSearchRepository().nearest_other(session, SCOPE, "g1", "e1", VECTOR))
        sql, params = session.sent[-1]
        assert found == Candidate("emp-2", "other", 0.71)
        assert "t.tenant_id = :tenant_id" in sql and "e.tenant_id = :tenant_id" in sql and "e.is_active" in sql and "t.is_current" in sql
        assert "NOT (e.group_id = :group_id AND e.external_user_id = :external_user_id)" in sql and "LIMIT 1" in sql
        assert params["tenant_id"] == "tenant-a" and params["group_id"] == "g1" and params["external_user_id"] == "e1" and "e1" not in sql

    def test_no_row_is_none_and_a_scope_without_a_tenant_is_refused(self):
        """@tc TC-API01-016-S04"""
        assert asyncio.run(DatabaseVectorSearchRepository().nearest_other(Session(), SCOPE, "g1", "e1", VECTOR)) is None
        with pytest.raises(ValueError):
            asyncio.run(DatabaseVectorSearchRepository().nearest_other(Session(), TenantScope.platform_wide("p"), "g1", "e1", VECTOR))


def pipeline(duplicates):
    store, _employees, templates, _ = build_service()
    log = MemoryLog()
    capture = CaptureStageService(OkDecoder(), OkGate(), OkLive())
    svc = EnrollmentPipelineService(EnrolRequirementPolicy(PolicyReader()), capture, Embedder(), store, CallRecordService(log),
                                    lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id), duplicates=duplicates)
    return svc, templates, log


class TestEnrolmentRefusesADuplicate:
    def test_a_duplicate_face_is_refused_with_its_code_and_nothing_is_saved(self):
        """@tc TC-API01-016-P05"""
        svc, templates, log = pipeline(service(0.80))
        with pytest.raises(PhotoRejectedException) as refused:
            asyncio.run(svc.enroll(FakeCommand()))
        assert refused.value.code == "DUPLICATE_FACE_DETECTED" and templates.rows == []
        assert [(r.outcome, r.reason_code) for r in log.rows] == [("refused", "DUPLICATE_FACE_DETECTED")]

    def test_a_face_that_is_not_a_duplicate_is_enrolled(self):
        """@tc TC-API01-016-P06"""
        svc, templates, log = pipeline(service(0.30))
        assert asyncio.run(svc.enroll(FakeCommand()))["enrolled"] is True and len(templates.rows) == 1

    def test_with_no_check_installed_enrolment_is_as_before(self):
        """@tc TC-API01-016-P07"""
        svc, templates, _ = pipeline(None)
        assert asyncio.run(svc.enroll(FakeCommand()))["enrolled"] is True and len(templates.rows) == 1

    def test_the_refusal_text_does_not_name_the_other_person(self):
        """@tc TC-API01-016-S05"""
        reply = RejectionReplyPolicy().reply_for("DUPLICATE_FACE_DETECTED")
        assert RejectionCode.DUPLICATE_FACE_DETECTED == "DUPLICATE_FACE_DETECTED" and "ID" in reply.message
        svc, _, _ = pipeline(service(0.80))
        with pytest.raises(PhotoRejectedException) as refused:
            asyncio.run(svc.enroll(FakeCommand()))
        assert "other-user" not in refused.value.message and "emp-9" not in refused.value.message
