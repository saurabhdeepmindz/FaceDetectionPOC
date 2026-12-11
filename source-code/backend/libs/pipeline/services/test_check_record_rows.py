"""
@file     libs/pipeline/services/test_check_record_rows.py
@module   Audit and logging
@description
  Tenant Admin sees every check in the log and the count, whatever the result.
  In plain words: Tenant Admin sees every check in the log and the count, whatever the result. Every check outcome leaves one log row and one count, and nothing private.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/pipeline/services/test_check_record_rows.py
@lld-synced v0.1
@status   built
@story    US-API02-008
@subtask  ST-API02-008-BE-03
"""

import asyncio

import pytest

from libs.common import TenantScope
from libs.pipeline import CallRecordService
from tests.security.helpers.enroll_app_kit import body, build, photo
from tests.security.helpers.memory_enrollment_kit import MemoryLog, MemoryUnitOfWork


class TestCheckRecordRows:
    """
    @class TestCheckRecordRows
    @story US-API02-008
    @subtask ST-API02-008-BE-03
    In plain words: matched, not matched, refused and failed checks each leave exactly one log row and one usage count.
    """

    def _run(self):
        kit = build()
        assert kit.enrol(payload=body("E-1", "face-1")).status_code == 200
        kit.log.rows.clear()
        kit.usage.counted.clear()
        return kit

    def test_one_row_and_one_count_per_outcome(self):
        """
        @tc TC-API02-008-J01
        @story US-API02-008
        """
        kit = self._run()
        kit.verify(person="E-1", face="face-1")  # matched
        kit.verify(person="E-1", face="face-other")  # not matched
        kit.verify(person="E-404", face="face-1")  # failed: not enrolled
        kit.identify(face="face-1")  # matched, identify
        assert [(r.call, r.outcome) for r in kit.log.rows] == [("verify", "matched"), ("verify", "not_matched"), ("verify", "failed"), ("identify", "matched")]
        assert len(kit.usage.counted) == len(kit.log.rows) == 4

    def test_refused_photo_is_logged_with_its_code(self):
        """
        @tc TC-API02-008-P01
        @story US-API02-008
        """
        from libs.pipeline import GateVerdict
        from tests.security.helpers.memory_enrollment_kit import OkGate

        gate = OkGate()
        kit = build(gate=gate)
        kit.enrol(payload=body("E-1", "face-1"))
        kit.log.rows.clear()
        kit.usage.counted.clear()
        gate.verdict = GateVerdict(False, "TOO_DARK", "Dark.", "Retake.")
        response = kit.verify(person="E-1", face="face-1")
        assert response.status_code == 422 and response.json()["error"]["code"] == "TOO_DARK"
        assert [(r.outcome, r.reason_code) for r in kit.log.rows] == [("refused", "TOO_DARK")] and len(kit.usage.counted) == 1

    def test_row_holds_no_image_name_or_vector(self):
        """
        @tc TC-API02-008-S01
        @story US-API02-008
        @owasp A09 AC-SEC-API-02-17
        """
        kit = self._run()
        kit.verify(person="E-1", face="face-1")
        row = kit.log.rows[0]
        text = str(row.__dict__)
        for leak in (photo("face-1"), "Asha", "vector", "embedding"):
            assert leak not in text
        # R127 (owner decision of 11 December 2026): the outside ID of the person and the match score are kept for the tenant's audit trail; never the name.
        assert row.external_user_id == "E-1" and isinstance(row.match_score, float)

    def test_row_and_count_commit_together(self):
        """
        @tc TC-API02-012-S03
        @story US-API02-012
        @owasp A04 AC-SEC-API-02-11
        """
        class BrokenUsage:
            async def count(self, tenant_id, count, photos=0, kind=None):
                raise RuntimeError("usage down")

        log, uow = MemoryLog(), MemoryUnitOfWork(MemoryLog())
        service = CallRecordService(log, BrokenUsage(), uow)
        with pytest.raises(RuntimeError):
            asyncio.run(service.record("t1", "fdk_a", "g", "matched", "r1", {"total": 1.0}, call="verify"))
        assert uow.scopes == [TenantScope.for_tenant("t1", "fdk_a")] and uow.rollbacks == 1
