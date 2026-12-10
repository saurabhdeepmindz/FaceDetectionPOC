"""
@file     apps/recognition_api/runtime/readiness_wiring.py
@module   Platform runtime
@description
  Installs the readiness check of the device API.
  In plain words: ready means the database answers, the cache answers and, with the real models, every model file is in the model folder; the check is public but says only ok or failed.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none (R86)
@lld-synced v0.1
@status   built
@story    US-API06-002
@subtask  ST-API06-002-BE-04
@contract C-API06-02
"""
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from starlette.concurrency import run_in_threadpool

from config.models import ModelSettings
from config.security_settings import SecuritySettings
from libs.observability import PingDatabaseRepository, ReadinessService

MODEL_FILES = ("face_detection_yunet_2023mar.onnx", "glintr100.onnx", "MiniFASNetV2.onnx", "MiniFASNetV1SE.onnx")


def model_probe(folder: Path, warm: Any = None) -> Callable[[], Awaitable[None]]:
    """A check that every model file the real parts load is in the folder and, when a warm-up is installed, that it has finished (a missing file or a pending warm-up is a failed check)."""

    async def probe() -> None:
        missing = [name for name in (*MODEL_FILES, "models.manifest.json") if not (folder / name).is_file()]
        if missing:
            raise FileNotFoundError("model files missing")
        if warm is not None and not warm.done:
            raise RuntimeError("models are still loading")

    return probe


def cache_probe(store: Any) -> Callable[[], Awaitable[None]]:
    async def probe() -> None:
        await run_in_threadpool(store.get, "readiness-probe")

    return probe


def install_readiness(app: FastAPI, settings: SecuritySettings) -> None:
    """Sets `app.state.readiness` from what is wired (database, cache, model files in real mode)."""
    probes: dict[str, Callable[[], Awaitable[None]]] = {}
    factory = getattr(app.state, "session_factory", None)
    if factory is not None:
        probes["database"] = PingDatabaseRepository(factory).ping
    store = getattr(app.state, "cache_store", None)
    if store is not None:
        probes["cache"] = cache_probe(store)
    if not settings.pipeline_stand_ins:
        probes["models"] = model_probe(Path(ModelSettings().model_dir), getattr(app.state, "warm_up", None))
    app.state.readiness = ReadinessService(probes)
