"""
@file     libs/pipeline/services/test_check_pipeline_service.py
@module   Device API: recognition
@description
  Tests of the check pipeline (verify).
  In plain words: a challenge works once; checks that are off are named; a refusal stores nothing and is logged.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/pipeline/services/test_check_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API02-002
@subtask  ST-API02-002-BE-03
"""

import asyncio
from dataclasses import dataclass

import pytest

from libs.common import TenantScope
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    CheckPipelineService,
    GateVerdict,
    PhotoRejectedException,
    TenantCheckPolicy,
)
from libs.recognition import UserNotEnrolledException, VerifyService
from tests.security.helpers.memory_enrollment_kit import (
    Embedder,
    MemoryLog,
    MemoryUnitOfWork,
    OkDecoder,
    OkGate,
    OkLive,
)
from tests.security.helpers.memory_recognition_kit import MemorySearch


@dataclass(frozen=True)
class Cmd:
    tenant_id: str = "tenant-a"
    key_id: str = "fdk_abc"
    external_user_id: str = "E-1"
    group_id: str = "g1"
    photos: tuple = ("QUJD", "REVG")
    ir_image: str | None = None
    challenge_id: str | None = None
    threshold: float | None = None


class Policies:
    def __init__(self, presence=True, liveness=True, check_photos=1) -> None:
        self.policy = TenantCheckPolicy(0.42, 0.3, presence, liveness, 1, False, False, False, False, check_photos=check_photos)

    def read(self, tenant_id):
        return self.policy


class Challenges(OkLive):
    def __init__(self, valid=("c" * 20,)) -> None:
        super().__init__()
        self.valid, self.used = set(valid), []

    def consume_challenge(self, tenant_id, challenge_id):
        self.used.append((tenant_id, challenge_id))
        ok = (tenant_id, challenge_id) in {("tenant-a", v) for v in self.valid}
        self.valid.discard(challenge_id) if ok else None
        return ok


def make(policies=None, live=None, gate=None, enrolled=True):
    search, log, live = MemorySearch(), MemoryLog(), live or Challenges()
    if enrolled:
        search.add("tenant-a", "g1", "E-1", (0.5,) * 512)
    capture = CaptureStageService(OkDecoder(), gate or OkGate(), live)
    verifier = VerifyService(MemoryUnitOfWork(), search)
    service = CheckPipelineService(live, policies or Policies(), capture, Embedder(), verifier, CallRecordService(log), lambda: "req-3")
    return service, log, live, search


class TestCheckPipeline:
    """
    @class TestCheckPipeline
    @story US-API02-002
    @subtask ST-API02-002-BE-03
    In plain words: the tests of the verify pipeline.
    """

    def test_match_returns_named_result_and_one_log_row(self):
        """
        @tc TC-API02-002-J01
        @story US-API02-002
        """
        service, log, _, _ = make()
        result = asyncio.run(service.verify(Cmd()))
        assert result["matched"] is True and result["similarity"] > 0.99 and result["threshold_used"] == 0.42
        assert result["checks_not_run"] == [] and "total" in result["timings_ms"]
        assert [(r.outcome, r.call, r.request_id) for r in log.rows] == [("matched", "verify", "req-3")]

    def test_the_reply_carries_a_time_for_each_stage(self):
        """
        @tc TC-API06-005-P30
        @story US-API06-005
        The capture, embed, match and total times are in the reply and in the log row.
        """
        service, log, _, _ = make()
        result = asyncio.run(service.verify(Cmd()))
        assert {"capture", "embed", "match", "total"} <= set(result["timings_ms"])
        assert all(isinstance(v, float) and v >= 0 for v in result["timings_ms"].values())

    def test_checks_switched_off_are_named_in_reply_and_log(self):
        """
        @tc TC-API02-002-S01
        @story US-API02-002
        @owasp A09 AC-SEC-API-02-17
        """
        service, log, live, _ = make(Policies(presence=False, liveness=False))
        result = asyncio.run(service.verify(Cmd()))
        assert result["checks_not_run"] == ["presence", "liveness"] and live.calls == 0
        assert log.rows[0].gate_figures["checks_not_run"] == ["presence", "liveness"]

    def test_gate_refusal_stops_before_any_comparison(self):
        """
        @tc TC-API02-002-P01
        @story US-API02-002
        """
        service, log, _, search = make(gate=OkGate(GateVerdict(False, "TOO_DARK", "Dark.", "Retake.")))
        with pytest.raises(PhotoRejectedException) as seen:
            asyncio.run(service.verify(Cmd()))
        assert seen.value.code == "TOO_DARK" and search.calls == [] and [(r.outcome, r.reason_code) for r in log.rows] == [("refused", "TOO_DARK")]

    def test_refusal_text_comes_from_the_standard_list(self):
        """
        @tc TC-API02-007-J02
        @story US-API02-007
        """
        service, _, _, _ = make(gate=OkGate(GateVerdict(False, "TOO_DARK", "gate wording", "gate hint")))
        with pytest.raises(PhotoRejectedException) as seen:
            asyncio.run(service.verify(Cmd()))
        assert (seen.value.code, seen.value.message) == ("TOO_DARK", "The photo is too dark.")

    def test_unknown_refusal_code_keeps_its_own_text(self):
        """
        @tc TC-API02-007-P02
        @story US-API02-007
        """
        service, _, _, _ = make(gate=OkGate(GateVerdict(False, "ODD_CODE", "own words", "own hint")))
        with pytest.raises(PhotoRejectedException) as seen:
            asyncio.run(service.verify(Cmd()))
        assert (seen.value.code, seen.value.message) == ("ODD_CODE", "own words")

    def test_not_enrolled_is_logged_failed_with_its_code(self):
        """
        @tc TC-API02-002-P02
        @story US-API02-002
        """
        service, log, _, _ = make(enrolled=False)
        with pytest.raises(UserNotEnrolledException):
            asyncio.run(service.verify(Cmd()))
        assert (log.rows[0].outcome, log.rows[0].reason_code) == ("failed", "USER_NOT_ENROLLED")

    def test_challenge_works_once(self):
        """
        @tc TC-API02-013-S01
        @story US-API02-013
        @owasp A04 AC-SEC-API-02-19
        """
        service, log, _, search = make()
        asyncio.run(service.verify(Cmd(challenge_id="c" * 20)))
        with pytest.raises(PhotoRejectedException) as replay:
            asyncio.run(service.verify(Cmd(challenge_id="c" * 20)))
        assert replay.value.code == "INVALID_OR_REPLAYED_CHALLENGE" and len(search.calls) == 1  # no decision on the replay
        assert [r.outcome for r in log.rows] == ["matched", "refused"]

    def test_foreign_or_unknown_challenge_is_refused_first(self):
        """
        @tc TC-API02-013-P01
        @story US-API02-013
        """
        service, _, _, search = make()
        for challenge in ("x" * 20, "c" * 20):
            with pytest.raises(PhotoRejectedException):
                asyncio.run(service.verify(Cmd(tenant_id="tenant-b", challenge_id=challenge)))
        assert search.calls == []
        assert TenantScope.for_tenant("tenant-a", "k")  # scope objects stay valid

    def test_request_threshold_is_reported(self):
        """
        @tc TC-API02-006-J03
        @story US-API02-006
        """
        service, log, _, _ = make()
        result = asyncio.run(service.verify(Cmd(threshold=0.99)))
        assert result["threshold_used"] == 0.99 and result["request_threshold_used"] is True and log.rows[0].strictness_used == "0.99"


class TestPhotosPerCheck:
    """
    @class TestPhotosPerCheck
    @story US-API02-002
    @subtask ST-API02-002-BE-03
    In plain words: the platform setting 'photos per check' (R124): one photo is enough by default; a higher setting refuses a call with fewer photos.
    """

    def test_one_photo_is_enough_by_default(self):
        """
        @tc TC-API02-002-P40
        @story US-API02-002
        In plain words: with the default setting a single photo is checked.
        """
        service, _, _, _ = make()
        assert asyncio.run(service.verify(Cmd(photos=("QUJD",)))) is not None

    def test_fewer_photos_than_the_setting_are_refused_with_400_naming_frames(self):
        """
        @tc TC-API02-002-P41
        @story US-API02-002
        In plain words: with the setting at 3, one or two photos give 400 INVALID_REQUEST for `frames`, before any picture is opened; three are accepted.
        """
        from libs.common import InvalidRequestException
        service, log, live, _ = make(policies=Policies(check_photos=3))
        for photos in (("QUJD",), ("QUJD", "REVG")):
            with pytest.raises(InvalidRequestException) as refused:
                asyncio.run(service.verify(Cmd(photos=photos)))
            assert refused.value.issues == [{"field": "frames", "rule": "too_few"}]
        assert asyncio.run(service.verify(Cmd(photos=("QUJD", "REVG", "R0hJ")))) is not None


class TestGroupGoesToTheCaptureStage:
    """
    @class TestGroupGoesToTheCaptureStage
    @story US-API04-003
    @subtask ST-API04-003-BE-12
    In plain words: the capture stage is told the group of the call, so the group's own gate limits can be used (R125).
    """

    def test_verify_hands_the_group_to_the_capture_stage(self):
        """
        @tc TC-API04-003-P07
        @story US-API04-003
        In plain words: the group of the command reaches `CaptureStageService.run`.
        """
        service, _, _, _ = make()
        seen = []
        real = service._capture.run

        def spy(*args, **kwargs):
            seen.append(kwargs.get("group_id"))
            return real(*args, **kwargs)

        service._capture.run = spy
        with pytest.raises(UserNotEnrolledException):  # the person is enrolled in g1; the capture stage has run before the search says so
            asyncio.run(service.verify(Cmd(group_id="gate-a")))
        assert seen == ["gate-a"]


class TestCheckPipelineIdentify:
    """
    @class TestCheckPipelineIdentify
    @story US-API02-003
    @subtask ST-API02-003-BE-05
    In plain words: the tests of the identify flow of the check pipeline.
    """

    def test_identify_returns_candidates_and_logs_one_row(self):
        """
        @tc TC-API02-003-J04
        @story US-API02-003
        """
        from libs.recognition import GroupSizeService, IdentifyService
        service, log, _, search = make()
        service._identifier = IdentifyService(MemoryUnitOfWork(), search, GroupSizeService(lambda t, g: _size()))
        cmd = IdCmd()
        result = asyncio.run(service.identify(cmd))
        assert result["matched"] is True and result["candidates"][0]["external_user_id"] == "E-1" and result["checks_not_run"] == []
        assert [(r.outcome, r.call) for r in log.rows] == [("matched", "identify")]


async def _size():
    return 3


@dataclass(frozen=True)
class IdCmd:
    tenant_id: str = "tenant-a"
    key_id: str = "fdk_abc"
    group_id: str = "g1"
    photos: tuple = ("QUJD", "REVG")
    ir_image: str | None = None
    challenge_id: str | None = None
    threshold: float | None = None
    top_k: int | None = None
