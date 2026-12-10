"""
@file     apps/recognition_api/runtime/test_readiness_wiring.py
@module   Platform runtime
@description  The readiness route of the device API: 503 when nothing is installed, 200 or 503 from the checks, the model file check, and no detail in the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-04
"""
import asyncio

from fastapi.testclient import TestClient

from apps.admin_api.main import create_app as create_admin
from apps.recognition_api.main import create_app
from apps.recognition_api.runtime.readiness_wiring import model_probe
from config.security_settings import SecuritySettings
from libs.observability import ReadinessService

REAL = {"database_url": "postgresql+asyncpg://u:p@localhost/x", "redis_url": "redis://localhost:6379/0", "audit_hmac_key": "k" * 32}


async def good() -> None:
    return None


async def bad() -> None:
    raise RuntimeError("down")


class TestReadinessRoute:
    def test_with_nothing_installed_the_device_api_is_not_ready(self):
        """@tc TC-API06-002-S33"""
        response = TestClient(create_app(SecuritySettings(environment="test"))).get("/health/ready")
        assert response.status_code == 503 and response.json()["outcome"] == "error" and response.json()["error"]["code"] == "SERVICE_UNAVAILABLE"

    def test_ready_is_200_and_a_failed_check_is_503_with_names_only(self):
        """@tc TC-API06-002-P32"""
        app = create_app(SecuritySettings(environment="test"))
        client = TestClient(app)
        app.state.readiness = ReadinessService({"database": good})
        assert client.get("/health/ready").json() == {"status": "ready", "checks": {"database": "ok"}}
        app.state.readiness = ReadinessService({"database": bad, "cache": good})
        reply = client.get("/health/ready")
        assert reply.status_code == 503 and reply.json()["error"]["fields"] == [{"name": "database", "message": "failed"}]
        assert reply.headers["cache-control"] == "no-store"

    def test_real_wiring_checks_database_cache_and_models(self):
        """@tc TC-API06-002-P33"""
        app = create_app(SecuritySettings(environment="test", pipeline_stand_ins=False, **REAL))
        assert sorted(app.state.readiness._probes) == ["cache", "database", "models"]

    def test_stand_in_wiring_has_no_model_check(self):
        """@tc TC-API06-002-P34"""
        app = create_app(SecuritySettings(environment="test", pipeline_stand_ins=True, **REAL))
        assert sorted(app.state.readiness._probes) == ["cache", "database"]

    def test_model_probe_fails_for_a_missing_file_and_passes_when_all_are_there(self, tmp_path):
        """@tc TC-API06-002-S34"""
        probe = model_probe(tmp_path)
        try:
            asyncio.run(probe())
            raise AssertionError("should fail")
        except FileNotFoundError:
            pass
        for name in ("face_detection_yunet_2023mar.onnx", "glintr100.onnx", "MiniFASNetV2.onnx", "MiniFASNetV1SE.onnx", "models.manifest.json"):
            (tmp_path / name).write_bytes(b"x")
        asyncio.run(probe())

    def test_the_admin_api_is_not_ready_without_a_database(self):
        """@tc TC-API06-002-S35"""
        response = TestClient(create_admin(SecuritySettings(environment="test"))).get("/health/ready")
        assert response.status_code == 503
