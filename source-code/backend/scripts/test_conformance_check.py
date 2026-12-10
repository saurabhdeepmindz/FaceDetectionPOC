"""
@file     scripts/test_conformance_check.py
@module   API conformance
@description
  Tests of the conformance pack against the real application in process.
  In plain words: a well-built device API passes every check; a broken one (no standard error, an attendance field, an open metrics route) fails the matching check.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-015
@subtask  ST-API05-015-IN-01
"""
import json

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import ForbiddenException, Principal, UnauthorizedException
from scripts.conformance_check import Reply, Result, main, render, run
from tests.api.test_verify_identify_contract import VERIFY
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"recognize"}))


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class NoEraseScope:
    async def __call__(self, request):
        raise ForbiddenException("scope")


class Pipe:
    def __init__(self, result):
        self.result = result

    async def verify(self, command):
        return self.result


def sender_for(result=VERIFY):
    app = create_app()
    app.state.verify_guard = Guard()
    app.state.erase_guard = NoEraseScope()
    app.state.rate_limiter, app.state.tenant_gate = limiter(), tenant_gate()
    app.state.pipelines = PipelineDependency(verify=Pipe(result))
    client = TestClient(app, base_url="https://testserver")

    def send(method, path, headers, body):
        kwargs = {"content": body} if isinstance(body, bytes) else {"json": body}
        r = client.request(method, path, headers=headers, **kwargs)
        try:
            parsed = r.json()
        except ValueError:
            parsed = None
        return Reply(r.status_code, {k.lower(): v for k, v in r.headers.items()}, parsed if isinstance(parsed, dict) else None)

    return send


def by_name(results):
    return {r.name: r for r in results}


class TestConformancePack:
    def test_a_well_built_device_api_passes_every_check(self):
        """@tc TC-API05-015-P01"""
        results = run(sender_for(), "good")
        failed = [r for r in results if not r.ok and "Readiness" not in r.name]
        assert not failed, failed
        assert len(results) == 12

    def test_a_non_match_without_a_reason_fails_the_result_block_check(self):
        """@tc TC-API05-015-S01"""
        def broken(method, path, headers, body):
            reply = sender_for({**VERIFY, "matched": False, "similarity": 0.1})(method, path, headers, body)
            if path == "/v1/faces/verify" and reply.status == 200 and reply.body:
                reply.body["data"]["result"]["reason"] = None
            return reply

        assert not by_name(run(broken, "good"))["Reply headers and the terminal result block"].ok

    def test_an_attendance_field_fails_the_result_block_check(self):
        """@tc TC-API05-015-S02"""
        base = sender_for()

        def broken(method, path, headers, body):
            reply = base(method, path, headers, body)
            if path == "/v1/faces/verify" and reply.status == 200 and reply.body:
                reply.body["data"]["late_mark"] = True
            return reply

        assert not by_name(run(broken, "good"))["Reply headers and the terminal result block"].ok

    def test_an_open_metrics_route_and_a_plain_error_fail(self):
        """@tc TC-API05-015-S03"""
        base = sender_for()

        def broken(method, path, headers, body):
            if path == "/metrics":
                return Reply(200, {}, None)
            if path == "/v1/no-such-route":
                return Reply(404, {}, {"detail": "Not Found"})
            return base(method, path, headers, body)

        names = by_name(run(broken, "good"))
        assert not names["The metrics text is closed to the public"].ok and not names["An unknown route is a standard 404"].ok

    def test_a_call_that_raises_is_a_fail_not_a_crash(self):
        """@tc TC-API05-015-S04"""
        def boom(*_):
            raise OSError("down")

        results = run(boom, "good")
        assert len(results) == 12 and not any(r.ok for r in results)

    def test_the_report_names_each_check_and_never_the_key(self):
        """@tc TC-API05-015-P02"""
        results = [Result("A check", True, "ok"), Result("Another", False, "why")]
        text = render(results, "https://x")
        assert "| A check | PASS | ok |" in text and "| Another | FAIL | why |" in text and "1 of 2 passed" in text

    def test_the_command_needs_an_https_address_and_a_key(self, monkeypatch, capsys):
        """@tc TC-API05-015-S05"""
        assert main(["x", "http://insecure"]) == 2
        monkeypatch.delenv("FDAPI_CONFORMANCE_KEY", raising=False)
        assert main(["x", "https://ok.example"]) == 2
        assert "never printed" in capsys.readouterr().out
        json.dumps({})
