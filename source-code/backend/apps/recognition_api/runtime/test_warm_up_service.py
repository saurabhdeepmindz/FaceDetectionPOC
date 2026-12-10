"""
@file     apps/recognition_api/runtime/test_warm_up_service.py
@module   Platform runtime
@description  The start-up warm-up: runs each step once, says ready only when all passed, keeps the service not ready on a failure, and the readiness route follows it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-06
"""
import asyncio

import pytest
from fastapi.testclient import TestClient

from apps.recognition_api.main import create_app
from apps.recognition_api.runtime.readiness_wiring import MODEL_FILES, model_probe
from apps.recognition_api.runtime.warm_up_service import WarmUpService
from config.security_settings import SecuritySettings
from libs.observability import ReadinessService


def boom() -> None:
    raise RuntimeError("model file D:/secret/path is bad")


class TestWarmUpService:
    def test_all_steps_run_once_and_the_state_is_ready(self):
        """@tc TC-API06-002-P35"""
        calls = []
        warm = WarmUpService({"a": lambda: calls.append("a"), "b": lambda: calls.append("b")})
        assert warm.state == "pending" and not warm.done
        warm.run()
        assert calls == ["a", "b"] and warm.state == "ready" and warm.done and warm.seconds is not None

    def test_a_failing_step_makes_it_failed_but_the_others_still_run(self, caplog):
        """@tc TC-API06-002-S36"""
        calls = []
        warm = WarmUpService({"a": boom, "b": lambda: calls.append("b")})
        warm.run()
        assert warm.state == "failed" and not warm.done and calls == ["b"]
        assert "secret" not in caplog.text and "a" in caplog.text  # only the name is logged

    def test_no_steps_is_ready(self):
        """@tc TC-API06-002-P36"""
        assert WarmUpService({}).done


class TestModelProbeWithWarmUp:
    def test_the_probe_fails_while_loading_and_passes_when_done(self, tmp_path):
        """@tc TC-API06-002-S37"""
        for name in (*MODEL_FILES, "models.manifest.json"):
            (tmp_path / name).write_bytes(b"x")
        warm = WarmUpService({"a": lambda: None})
        probe = model_probe(tmp_path, warm)
        with pytest.raises(RuntimeError):
            asyncio.run(probe())
        warm.run()
        asyncio.run(probe())

    def test_the_service_starts_the_warm_up_in_the_background(self):
        """@tc TC-API06-002-P37"""
        app = create_app(SecuritySettings(environment="test"))
        calls = []
        app.state.warm_up = WarmUpService({"a": lambda: calls.append(1)})
        app.state.readiness = ReadinessService({"models": lambda: _wait(app.state.warm_up)})
        with TestClient(app) as client:
            for _ in range(50):
                if app.state.warm_up.done:
                    break
                import time

                time.sleep(0.05)
            assert calls == [1] and client.get("/health/ready").status_code == 200


async def _wait(warm: WarmUpService) -> None:
    if not warm.done:
        raise RuntimeError("loading")
