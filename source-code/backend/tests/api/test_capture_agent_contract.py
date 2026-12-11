"""
@file     tests/api/test_capture_agent_contract.py
@module   Device API
@description
  Contract test between the capture agent and the device API.
  In plain words: the request the agent builds is accepted by the real request schema of the identify call, the agent reads a real answer of the identify presenter, and the pair answer has the field the agent keeps.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-006, US-API03-019
@subtask  ST-API10-006-BE-01, ST-API03-019-BE-02
@contract C-API10-06, C-API03-03
@owasp    A02 A07
"""
import base64
import json
import sys
from pathlib import Path

AGENT = str(Path(__file__).resolve().parents[3] / "capture-agent")
if AGENT not in sys.path:
    sys.path.insert(0, AGENT)

from fdapi_agent.agent import CaptureAgent, _read  # noqa: E402
from fdapi_agent.api_client import ApiClient, complete_body, identify_body  # noqa: E402
from fdapi_agent.frame_source import FrameSource  # noqa: E402

from apps.recognition_api.presenters.identify_response_presenter import IdentifyResponsePresenter  # noqa: E402
from apps.recognition_api.schemas.liveness.challenge_complete_request_schema import ChallengeCompleteRequest  # noqa: E402
from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest  # noqa: E402
from libs.common import ErrorBodyService  # noqa: E402
from libs.pipeline import HeadTurnRequiredException  # noqa: E402

CHALLENGE = "c" * 24


class TestAgentContract:
    def test_the_identify_body_is_accepted_by_the_real_schema(self):
        pictures = [b"\xff\xd8\xff\xe0" + bytes([i]) * 40 for i in range(3)]
        command = IdentifyRequest.from_body(identify_body(pictures, CHALLENGE, "main")).to_command("tenant-1", "key-1")
        assert command.group_id == "main"
        assert [base64.b64decode(f) for f in identify_body(pictures, CHALLENGE, "main")["frames"]] == pictures

    def test_a_one_photo_body_is_accepted_by_the_real_schema(self):
        """@tc TC-API02-002-C42  R124: ABC's terminal sends one photo for each check."""
        picture = b"\xff\xd8\xff\xe0" + b"\x07" * 40
        command = IdentifyRequest.from_body(identify_body([picture], CHALLENGE, "main")).to_command("tenant-1", "key-1")
        assert len(command.photos) == 1 and base64.b64decode(command.photos[0]) == picture

    def test_the_agent_reads_a_real_matched_answer(self):
        result = {"matched": True, "candidates": [{"tenant_id": "tenant-1", "group_id": "main", "external_user_id": "emp-7", "similarity": 0.93}],
                  "liveness": {"is_live": True, "tier": "burst", "score": 0.9, "reason": None}, "timings_ms": {}, "checks_not_run": []}
        body = IdentifyResponsePresenter().present(result, "req-1", "tenant-1", "main", ["recognize"])
        read = _read(body, 0.5)
        assert read.status == "recognised" and read.employee_id == "emp-7" and read.request_id == "req-1" and 0.9 < read.score <= 1.0

    def test_the_agent_reads_a_real_non_match_and_a_failed_live_check(self):
        miss = IdentifyResponsePresenter().present({"matched": False, "candidates": [], "liveness": {"is_live": True, "tier": "burst"}}, "req-2", "tenant-1", "main", ["recognize"])
        assert _read(miss, 0.1).status == "not_recognised"
        spoof = IdentifyResponsePresenter().present({"matched": False, "candidates": [], "liveness": {"is_live": False, "tier": "burst", "reason": "spoof"}}, "req-3", "tenant-1", "main", ["recognize"])
        assert "live-person" in _read(spoof, 0.1).message


class Camera(FrameSource):
    def burst(self, count, gap_seconds):
        return [b"\xff\xd8\xff\xe0" + bytes([i]) * 40 for i in range(count)]


class TestHeadTurnContract:
    def test_the_complete_body_is_accepted_by_the_real_schema(self):
        """@tc TC-API03-019-P01"""
        pictures = [b"\xff\xd8\xff\xe0" + bytes([i]) * 40 for i in range(5)]
        command = ChallengeCompleteRequest.from_body(complete_body(pictures, "t" * 32)).to_command("tenant-1", "key-1")
        assert command.token == "t" * 32 and len(command.photos) == 5

    def test_the_agent_follows_the_real_challenge_reply_to_the_real_complete_route_body(self):
        """@tc TC-API03-019-P02"""
        refusal = ErrorBodyService().build(HeadTurnRequiredException("t" * 32, "turn_left", 9.0, 35, "Turn your head slowly to your left."), "req-1").to_dict()
        calls, said = [], []

        def transport(method, url, headers, body, timeout):
            path = url.split("//", 1)[1].split("/", 1)[1]
            calls.append((path, json.loads(body) if body else None))
            if path.endswith("sessions/challenge"):
                return 200, json.dumps({"data": {"challenge_id": "c" * 24}}).encode()
            if path.endswith("faces/identify"):
                return 422, json.dumps(refusal).encode()
            return 200, json.dumps({"request_id": "r", "data": {"matched": True, "best_match": {"external_user_id": "emp-7"}, "liveness": {"is_live": True}}}).encode()

        result = CaptureAgent(ApiClient(None, "https://api.example.org", "k", transport), Camera(), "main", gap_seconds=0, say=said.append, settle_seconds=0).check_once()
        assert result.status == "recognised" and said and "left" in said[0]
        assert [c[0] for c in calls] == ["v1/sessions/challenge", "v1/faces/identify", "v1/faces/challenge-complete"]
        ChallengeCompleteRequest.from_body(calls[2][1]).to_command("tenant-1", "key-1")


class TestFlashContract:
    """R117: the agent reads the real answer of the flash challenge and builds a body the real schema accepts."""

    def test_the_agent_reads_a_real_flash_challenge_answer(self):
        from datetime import UTC, datetime

        from apps.recognition_api.schemas.liveness.challenge_response_schema import ChallengeResponse
        from libs.common import FakeClock
        from libs.liveness import ChallengeService
        from tests.security.helpers.memory_challenge_store import MemoryChallengeStore

        clock = FakeClock()
        issued = ChallengeService(MemoryChallengeStore(clock), clock).issue("tenant-1", with_flash=True)
        answer = ChallengeResponse.from_challenge(issued, "req-9").model_dump(mode="json")
        seen = []

        def transport(method, url, headers, body, timeout):
            seen.append(url)
            return 200, json.dumps(answer).encode()

        challenge_id, colours = ApiClient(None, "https://api.example.org", "k", transport).challenge_with_flash()
        assert seen[0].endswith("/v1/sessions/challenge?flash=true") and challenge_id == issued.challenge_id and colours == list(issued.flash_sequence)
        assert datetime.now(UTC)  # the answer carries expires_at as text; the agent ignores it

    def test_a_flash_burst_body_with_the_flash_challenge_id_is_accepted_by_the_real_schema(self):
        pictures = [b"\xff\xd8\xff\xe0" + bytes([i]) * 40 for i in range(4)]
        command = IdentifyRequest.from_body(identify_body(pictures, "fl-" + "c" * 32, "main")).to_command("tenant-1", "key-1")
        assert command.challenge_id.startswith("fl-") and len(command.photos) == 4
