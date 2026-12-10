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
@story    US-API10-006
@subtask  ST-API10-006-BE-01
@contract C-API10-06
@owasp    A02 A07
"""
import base64
import sys
from pathlib import Path

AGENT = str(Path(__file__).resolve().parents[3] / "capture-agent")
if AGENT not in sys.path:
    sys.path.insert(0, AGENT)

from fdapi_agent.agent import _read  # noqa: E402
from fdapi_agent.api_client import identify_body  # noqa: E402

from apps.recognition_api.presenters.identify_response_presenter import IdentifyResponsePresenter  # noqa: E402
from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest  # noqa: E402

CHALLENGE = "c" * 24


class TestAgentContract:
    def test_the_identify_body_is_accepted_by_the_real_schema(self):
        pictures = [b"\xff\xd8\xff\xe0" + bytes([i]) * 40 for i in range(3)]
        command = IdentifyRequest.from_body(identify_body(pictures, CHALLENGE, "main")).to_command("tenant-1", "key-1")
        assert command.group_id == "main"
        assert [base64.b64decode(f) for f in identify_body(pictures, CHALLENGE, "main")["frames"]] == pictures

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
