"""
@file     scripts/test_load_run.py
@module   Acceptance
@description
  Tests of the load and spike run script.
  In plain words: the numbers are worked out right, the verdict follows the targets, the key is never printed, and a short run against a local server gives a passing report.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@pseudo-source none (R123)
@lld-synced v0.1
@status   built
@story    US-API09-005, US-API09-006
@subtask  ST-API09-005-BE-01
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from scripts import load_run
from scripts.load_run import Phase, Sample, percentile, render, run, summarise


class Handler(BaseHTTPRequestHandler):
    seen_keys: list = []
    status = 200

    def do_GET(self):
        Handler.seen_keys.append(self.headers.get("X-API-Key"))
        self.send_response(Handler.status)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"{}")

    def log_message(self, *args):
        return None


@pytest.fixture()
def server():
    Handler.seen_keys, Handler.status = [], 200
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}"
    httpd.shutdown()


class TestLoadRun:
    """
    @class TestLoadRun
    @story US-API09-005, US-API09-006
    @subtask ST-API09-005-BE-01
    In plain words: the arithmetic, the verdict and one real run.
    """

    def test_percentile_is_nearest_rank(self):
        """
        @tc TC-API09-005-P01
        @story US-API09-005
        In plain words: the 95th of 20 values is the 19th; an empty list is 0.
        """
        assert percentile(list(range(1, 21)), 95) == 19 and percentile([], 95) == 0.0 and percentile([7], 50) == 7

    def test_a_fast_phase_passes_and_a_slow_one_fails(self):
        """
        @tc TC-API09-005-P02
        @story US-API09-005
        In plain words: 300 requests of 100 ms in 10 seconds pass; the same at 400 ms fail on speed.
        """
        fast = summarise(Phase("steady", 4, 10.0, [Sample(0.1, 200)] * 300))
        slow = summarise(Phase("steady", 4, 10.0, [Sample(0.4, 200)] * 300))
        assert fast["passed"] and fast["per_second"] == 30.0 and fast["p95_ms"] == 100.0
        assert not slow["passed"] and not slow["checks"]["avg_ms"] and slow["checks"]["throughput"]

    def test_server_errors_and_connection_failures_fail_the_run_but_429_does_not(self):
        """
        @tc TC-API09-005-S01
        @story US-API09-005
        In plain words: one 500 in 300 is over 0.1 per cent; status 0 (no answer) counts as a server error; a 429 is counted apart.
        """
        samples = [Sample(0.05, 200)] * 299
        assert not summarise(Phase("p", 4, 10.0, [*samples, Sample(0.05, 500)]))["passed"]
        assert not summarise(Phase("p", 4, 10.0, [*samples, Sample(0.05, 0)]))["passed"]
        limited = summarise(Phase("p", 4, 10.0, [*samples, Sample(0.05, 429)]))
        assert limited["passed"] and limited["rate_limited"] == 1

    def test_a_phase_with_no_answer_fails(self):
        """
        @tc TC-API09-005-F01
        @story US-API09-005
        In plain words: no requests at all is a failure, not a pass.
        """
        assert not summarise(Phase("p", 4, 10.0, []))["passed"]

    def test_a_real_short_run_against_a_local_server(self, server):
        """
        @tc TC-API09-006-J01
        @story US-API09-006
        In plain words: three phases are run, the key goes in the header only, and the report names the phases and gives a verdict.
        """
        result = run(server, "/health/ready", "GET", None, "fdk_secretvalue", workers=2, seconds=1.0, spike=2, targets={**load_run.TARGETS, "min_per_second": 1.0})
        assert [p["phase"] for p in result["phases"]] == ["steady", "spike", "recovery"] and result["passed"]
        assert set(Handler.seen_keys) == {"fdk_secretvalue"}
        text = render(result)
        assert "PASS" in text and "fdk_secretvalue" not in text and "fdk_secretvalue" not in json.dumps(result)

    def test_a_bad_setting_is_refused_before_anything_is_sent(self):
        """
        @tc TC-API09-006-S01
        @story US-API09-006
        In plain words: a non-http address, too many workers or an endless run exit with 2.
        """
        assert load_run.main(["--base-url", "ftp://x"]) == 2
        assert load_run.main(["--base-url", "http://x", "--workers", "5000"]) == 2
        assert load_run.main(["--base-url", "http://x", "--seconds", "100000"]) == 2
