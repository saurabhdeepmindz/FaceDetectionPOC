"""
@file     libs/pipeline/services/test_head_turn_pipeline.py
@module   Device API: live person
@description
  Tests of the head-turn challenge in the check pipeline: issue on a borderline burst, finish with the token, and every refusal on the way.
  In plain words: a borderline check gets a token instead of a spoof refusal; the token works once, for its tenant; the check then runs again on the new photos.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-11
"""
import asyncio
import json
from dataclasses import dataclass

import pytest

from libs.common import ServiceUnavailableException
from libs.liveness import HeadTurnChallengeService, TurnVerdict
from libs.pipeline import CallRecordService, CaptureStageService, CheckPipelineService, HeadTurnRequiredException, PhotoRejectedException, TenantCheckPolicy
from libs.pipeline.ports.live_person_port import LiveVerdict
from libs.recognition import VerifyService
from tests.security.helpers.memory_enrollment_kit import Embedder, MemoryLog, MemoryUnitOfWork, OkDecoder, OkGate
from tests.security.helpers.memory_recognition_kit import MemorySearch

TOKEN_KEYS = {"challenge_token", "direction", "required_yaw_change_deg", "expires_in_seconds", "instruction", "complete_route"}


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
    top_k: int | None = None


class Policies:
    policy = TenantCheckPolicy(0.42, 0.3, True, True, 1, False, False, False, False)

    def read(self, tenant_id):
        return self.policy


class Live:
    """A live-person stage that answers a borderline refusal when it may, and a pass when it may not."""

    def __init__(self, borderline=True, always_borderline=False):
        self.borderline, self.always, self.asked = borderline, always_borderline, []

    def consume_challenge(self, tenant_id, challenge_id):
        return True

    def check(self, images, tier, pass_mark=None, allow_challenge=False, flash_key=None):
        self.asked.append(allow_challenge)
        if self.always or (self.borderline and allow_challenge):
            return LiveVerdict(False, tier, 0.5, "HEAD_TURN_CHALLENGE_REQUIRED", "A short turn.")
        return LiveVerdict(True, tier, 0.9)


class Store:
    def __init__(self, fail_put=False, fail_take=False):
        self.data, self.fail_put, self.fail_take = {}, fail_put, fail_take

    def put(self, token, record, ttl):
        if self.fail_put:
            raise OSError("down")
        self.data[token] = record

    def take(self, token):
        if self.fail_take:
            raise OSError("down")
        return self.data.pop(token, None)


class TurnCheck:
    def __init__(self, ok=True):
        self.ok, self.calls = ok, []

    def check(self, images, direction):
        self.calls.append((len(images), direction))
        return TurnVerdict(self.ok, None if self.ok else "HEAD_TURN_CHALLENGE_FAILED", 12.0 if self.ok else 2.0, 0.9)


class Identifier:
    def __init__(self):
        self.calls = []

    async def identify(self, scope, group_id, vector, top_k, site, minimum, requested):
        self.calls.append((scope.tenant_id, group_id, top_k, requested))

        class Found:
            matched, candidates = True, [{"external_user_id": "E-1", "similarity": 0.9}]
            threshold_used, request_threshold_used, request_threshold_changed = 0.42, False, False

        return Found()


def make(live=None, store=None, turn=None, with_turns=True):
    search, log, live, store = MemorySearch(), MemoryLog(), live or Live(), store or Store()
    search.add("tenant-a", "g1", "E-1", (0.5,) * 512)
    capture = CaptureStageService(OkDecoder(), OkGate(), live)
    turns = HeadTurnChallengeService(store) if with_turns else None
    check = turn or TurnCheck()
    service = CheckPipelineService(live, Policies(), capture, Embedder(), VerifyService(MemoryUnitOfWork(), search), CallRecordService(log), lambda: "req-9",
                                   identifier=Identifier(), turns=turns, turn_check=check if with_turns else None)
    return service, log, live, store, check


def first_refusal(service, command=None):
    with pytest.raises(HeadTurnRequiredException) as refused:
        asyncio.run(service.verify(command or Cmd()))
    return refused.value


class TestIssue:
    def test_a_borderline_burst_gets_a_token_and_not_a_spoof_refusal(self):
        """@tc TC-API03-018-P16"""
        service, log, live, store, _ = make()
        refusal = first_refusal(service)
        assert refusal.code == "HEAD_TURN_CHALLENGE_REQUIRED" and refusal.http_status == 422 and set(refusal.details) == TOKEN_KEYS
        assert refusal.details["direction"] in ("turn_left", "turn_right") and refusal.details["complete_route"] == "/v1/faces/challenge-complete"
        assert live.asked == [True] and len(store.data) == 1
        assert [(r.outcome, r.reason_code) for r in log.rows] == [("refused", "HEAD_TURN_CHALLENGE_REQUIRED")]

    def test_the_stored_record_has_the_call_but_no_picture_and_no_template(self):
        """@tc TC-API03-018-S14"""
        service, _, _, store, _ = make()
        first_refusal(service, Cmd(threshold=0.6))
        record = json.loads(next(iter(store.data.values())))
        assert record == {"tenant_id": "tenant-a", "call": "verify", "group_id": "g1", "external_user_id": "E-1", "direction": record["direction"], "top_k": None, "threshold": 0.6}
        assert "QUJD" not in json.dumps(record)

    def test_without_the_service_the_check_never_asks_for_a_challenge(self):
        """@tc TC-API03-018-P17"""
        service, _, live, _, _ = make(live=Live(borderline=True), with_turns=False)
        assert asyncio.run(service.verify(Cmd()))["matched"] is True and live.asked == [False]

    def test_a_store_that_fails_when_issuing_refuses_the_call_with_503(self):
        """@tc TC-API03-018-S15"""
        service, log, _, _, _ = make(store=Store(fail_put=True))
        with pytest.raises(ServiceUnavailableException):
            asyncio.run(service.verify(Cmd()))
        assert log.rows[0].outcome == "failed"

    def test_a_clear_pass_issues_nothing(self):
        """@tc TC-API03-018-P18"""
        service, _, _, store, _ = make(live=Live(borderline=False))
        assert asyncio.run(service.verify(Cmd()))["matched"] is True and store.data == {}


class TestComplete:
    def test_the_token_finishes_the_verify_on_the_new_photos(self):
        """@tc TC-API03-018-P19"""
        service, log, live, _, check = make()
        token = first_refusal(service).details["challenge_token"]
        done = asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG", "R0hJ")))
        assert done["call"] == "verify" and done["group_id"] == "g1" and done["result"]["matched"] is True and done["result"]["external_user_id"] == "E-1"
        assert done["result"]["liveness"]["reason"] == "LIVE_3D_HEAD_TURN_VERIFIED" and live.asked == [True, False]
        assert check.calls == [(3, check.calls[0][1])] and [r.outcome for r in log.rows] == ["refused", "matched"]

    def test_an_identify_is_finished_as_an_identify_with_its_group_and_top_k(self):
        """@tc TC-API03-018-P20"""
        service, _, _, _, _ = make()
        cmd = Cmd(top_k=4)
        with pytest.raises(HeadTurnRequiredException) as refused:
            asyncio.run(service.identify(cmd))
        done = asyncio.run(service.complete("tenant-a", "fdk_abc", refused.value.details["challenge_token"], ("QUJD", "REVG")))
        assert done["call"] == "identify" and done["group_id"] == "g1" and done["result"]["matched"] is True
        assert service._identifier.calls == [("tenant-a", "g1", 4, None)]

    def test_the_token_works_once(self):
        """@tc TC-API03-018-S16"""
        service, log, _, _, check = make()
        token = first_refusal(service).details["challenge_token"]
        asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        with pytest.raises(PhotoRejectedException) as again:
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        assert again.value.code == "INVALID_OR_REPLAYED_CHALLENGE" and len(check.calls) == 1

    def test_a_token_of_another_tenant_is_refused_and_cannot_be_used_by_its_owner_afterwards(self):
        """@tc TC-API03-018-S17"""
        service, _, _, _, check = make()
        token = first_refusal(service).details["challenge_token"]
        with pytest.raises(PhotoRejectedException) as foreign:
            asyncio.run(service.complete("tenant-b", "fdk_other", token, ("QUJD", "REVG")))
        assert foreign.value.code == "INVALID_OR_REPLAYED_CHALLENGE"
        with pytest.raises(PhotoRejectedException):
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        assert check.calls == []

    def test_an_unknown_token_is_refused(self):
        """@tc TC-API03-018-S18"""
        service, _, _, _, _ = make()
        with pytest.raises(PhotoRejectedException) as unknown:
            asyncio.run(service.complete("tenant-a", "fdk_abc", "never-issued-token-0000", ("QUJD", "REVG")))
        assert unknown.value.code == "INVALID_OR_REPLAYED_CHALLENGE"

    def test_a_head_that_did_not_turn_is_refused_and_not_matched(self):
        """@tc TC-API03-018-S19"""
        service, log, _, _, _ = make(turn=TurnCheck(ok=False))
        token = first_refusal(service).details["challenge_token"]
        with pytest.raises(PhotoRejectedException) as failed:
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        assert failed.value.code == "HEAD_TURN_CHALLENGE_FAILED" and not isinstance(failed.value, HeadTurnRequiredException)
        assert [(r.outcome, r.reason_code) for r in log.rows][-1] == ("refused", "HEAD_TURN_CHALLENGE_FAILED")

    def test_a_resumed_check_is_never_given_a_second_challenge(self):
        """@tc TC-API03-018-S20"""
        service, _, live, store, _ = make(live=Live(always_borderline=True))
        token = first_refusal(service).details["challenge_token"]
        with pytest.raises(PhotoRejectedException) as second:
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        assert not isinstance(second.value, HeadTurnRequiredException) and store.data == {} and live.asked == [True, False]

    def test_a_store_that_fails_when_taking_refuses_with_503_and_a_missing_service_too(self):
        """@tc TC-API03-018-S21"""
        service, _, _, store, _ = make()
        token = first_refusal(service).details["challenge_token"]
        store.fail_take = True
        with pytest.raises(ServiceUnavailableException):
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        bare, _, _, _, _ = make(with_turns=False)
        with pytest.raises(ServiceUnavailableException):
            asyncio.run(bare.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))

    def test_the_new_photos_go_through_the_whole_check_again(self):
        """@tc TC-API03-018-S22"""
        service, _, _, _, _ = make()
        token = first_refusal(service).details["challenge_token"]
        service._capture._gate = OkGate(__import__("libs.pipeline", fromlist=["GateVerdict"]).GateVerdict(False, "TOO_BLURRY", "Blur.", "Retake."))
        with pytest.raises(PhotoRejectedException) as blurred:
            asyncio.run(service.complete("tenant-a", "fdk_abc", token, ("QUJD", "REVG")))
        assert blurred.value.code == "TOO_BLURRY"
