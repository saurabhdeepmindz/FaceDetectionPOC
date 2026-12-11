"""
@file     tests/api/test_telemetry_accuracy_route.py
@module   Device API: telemetry
@description
  Tests of GET /v1/telemetry/parameters, /evaluations, /steps and /export (R118).
  In plain words: a key is needed; the tenant is the key's, never a parameter; the key reads as a Viewer; names that are not on the list are not passed on; a bad run or panel is 400; a run of another tenant is 404; the export is a CSV that is recorded in the audit log and refused when it cannot be recorded; no service is 503; a flood is 429.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.2.md
@pseudo-source none (R118)
@lld-synced v0.2
@status   built
@story    US-TEN10-005
@subtask  ST-TEN10-005-BE-02
@contract C-TEN10-05, C-TEN10-06, C-TEN10-07
@owasp    A01 A03 A09 AC-SEC-TEN-17-01 AC-SEC-TEN-17-02 AC-SEC-TEN-17-06
"""
import pytest
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import ForbiddenException, InvalidRequestException, Principal, RoleCode, ServiceUnavailableException
from libs.telemetry.errors.run_not_found_exception import RunNotFoundException
from tests.api.test_telemetry_route import Counter, Guard

PATHS = ("/v1/telemetry/parameters", "/v1/telemetry/evaluations", "/v1/telemetry/steps")


class Accuracy:
    def __init__(self) -> None:
        self.calls = []

    async def parameters(self, actor, query):
        self.calls.append(("parameters", actor, query))
        if query["run"] == "abc":
            raise InvalidRequestException([("run", "invalid")])
        if query["run"] == "99":
            raise RunNotFoundException()
        return {"parameters": [{"key": "far"}], "source_line": None}

    async def evaluations(self, actor, query):
        self.calls.append(("evaluations", actor, query))
        return {"runs": [], "threshold_curve": [], "spoof_curve": []}

    async def steps(self, actor, query):
        self.calls.append(("steps", actor, query))
        return {"steps": [], "total_ms": 0}

    async def export_csv(self, actor, query):
        self.calls.append(("export_csv", actor, query))
        if query["panel"] not in ("parameters", "threshold", "spoof", "steps"):
            raise InvalidRequestException([("panel", "invalid")])
        if query["panel"] == "steps":
            raise ServiceUnavailableException()  # the audit store is missing
        return "\ufeffParameter,Value\r\nFAR,1\r\n", "accuracy-parameters-2026-12-11.csv"


def client(service=True, guard=True, allowed=True):
    app = create_app()
    fake = Accuracy()
    if guard:
        app.state.telemetry_guard = Guard()
    app.state.rate_limiter = RateLimitDependency(Counter(allowed), SecuritySettings(environment="test"))
    if service:
        app.state.accuracy = fake
    return TestClient(app, base_url="https://testserver"), fake


def get(c, path, key="good", query=""):
    return c.get(path + query, headers={"X-API-Key": key})


class TestAccuracyRoutes:
    @pytest.mark.parametrize("path", PATHS)
    def test_a_key_reads_each_panel_in_the_standard_envelope(self, path):
        """@tc TC-TEN10-005-P01"""
        c, service = client()
        reply = get(c, path, query="?run=3")
        assert reply.status_code == 200 and reply.headers["cache-control"] == "no-store"
        body = reply.json()
        assert body["outcome"] == "ok" and body["error"] is None and body["data"]
        assert service.calls[0][2] == {"run": "3", "panel": None} and reply.headers["x-ratelimit-remaining"] == "3"

    def test_the_export_is_a_csv_download_named_by_the_service(self):
        """@tc TC-TEN10-005-P02"""
        c, service = client()
        reply = get(c, "/v1/telemetry/export", query="?panel=parameters")
        assert reply.status_code == 200 and reply.headers["content-type"].startswith("text/csv")
        assert 'filename="accuracy-parameters-2026-12-11.csv"' in reply.headers["content-disposition"] and reply.headers["cache-control"] == "no-store"
        assert reply.content.startswith("\ufeff".encode()) and service.calls[0][2]["panel"] == "parameters"

    def test_the_tenant_is_the_keys_and_the_key_reads_as_a_viewer(self):
        """@tc TC-TEN10-005-S01"""
        c, service = client()
        get(c, PATHS[0], query="?tenant_id=other-tenant&gate=other")
        actor, query = service.calls[0][1], service.calls[0][2]
        assert actor.tenant_id == "tenant-a" and int(actor.role) == int(RoleCode.VIEWER)
        assert set(query) == {"run", "panel"}  # nothing else is passed on

    @pytest.mark.parametrize("path", [*PATHS, "/v1/telemetry/export"])
    def test_no_key_and_a_wrong_key_are_401(self, path):
        """@tc TC-TEN10-005-S02"""
        c, _ = client()
        assert c.get(path).status_code == 401 and get(c, path, key="wrong").status_code == 401

    def test_a_bad_run_is_400_and_a_run_of_another_tenant_is_404(self):
        """@tc TC-TEN10-005-S03"""
        c, _ = client()
        bad = get(c, PATHS[0], query="?run=abc")
        assert bad.status_code == 400 and bad.json()["error"]["code"] == "INVALID_REQUEST"
        assert get(c, PATHS[0], query="?run=99").status_code == 404

    def test_an_unknown_panel_is_400_and_an_export_that_cannot_be_recorded_gives_no_file(self):
        """@tc TC-TEN10-005-S04"""
        c, _ = client()
        assert get(c, "/v1/telemetry/export", query="?panel=secret").status_code == 400
        refused = get(c, "/v1/telemetry/export", query="?panel=steps")
        assert refused.status_code == 503 and "csv" not in refused.headers.get("content-type", "")

    @pytest.mark.parametrize("path", [*PATHS, "/v1/telemetry/export"])
    def test_no_service_installed_fails_closed_with_503(self, path):
        """@tc TC-TEN10-005-S05"""
        c, _ = client(service=False)
        assert get(c, path, query="?panel=parameters").status_code == 503

    def test_a_flood_is_429(self):
        """@tc TC-TEN10-005-S06"""
        c, _ = client(allowed=False)
        assert get(c, PATHS[0]).status_code == 429

    def test_a_key_without_the_scope_is_403(self):
        """@tc TC-TEN10-005-S07"""
        class NoScope:
            async def __call__(self, request):
                raise ForbiddenException("scope")

        c, _ = client()
        c.app.state.telemetry_guard = NoScope()
        assert get(c, PATHS[0]).status_code == 403
