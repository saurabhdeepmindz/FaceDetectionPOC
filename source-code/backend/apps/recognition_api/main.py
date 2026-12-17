"""
@file     apps/recognition_api/main.py
@module   Device API
@description
  Builds the device API application: error handling, routers and the outer middleware.
  In plain words: `create_app()` returns the FastAPI app of the device API; the guards, pipelines and services are put on `app.state` at start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/main.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-09
"""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from starlette.concurrency import run_in_threadpool

from apps.recognition_api.documentation.openapi_enrichment import enrich
from apps.recognition_api.middleware.body_size_middleware import BodySizeMiddleware
from apps.recognition_api.middleware.processing_time_middleware import ProcessingTimeMiddleware
from apps.recognition_api.middleware.rate_limit_headers_middleware import RateLimitHeadersMiddleware
from apps.recognition_api.middleware.request_id_middleware import RequestIdMiddleware
from apps.recognition_api.middleware.request_metrics_middleware import RequestMetricsMiddleware
from apps.recognition_api.middleware.security_headers_middleware import SecurityHeadersMiddleware
from apps.recognition_api.middleware.transport_guard_middleware import TransportGuardMiddleware
from apps.recognition_api.presenters.error_presenter import ErrorPresenter
from apps.recognition_api.routers.enrollment.faces_router import router as faces_router
from apps.recognition_api.routers.health.health_router import router as health_router
from apps.recognition_api.routers.health.metrics_router import build_access
from apps.recognition_api.routers.health.metrics_router import router as metrics_router
from apps.recognition_api.routers.liveness.challenge_complete_router import router as challenge_complete_router
from apps.recognition_api.routers.recognition.identify_multi_router import router as identify_multi_router
from apps.recognition_api.routers.liveness.challenge_router import router as challenge_router
from apps.recognition_api.routers.liveness.liveness_router import router as liveness_router
from apps.recognition_api.routers.presence_gate import router as inspect_frame_router
from apps.recognition_api.routers.recognition.identify_router import router as identify_router
from apps.recognition_api.routers.recognition.verify_router import router as verify_router
from apps.recognition_api.routers.telemetry.telemetry_router import router as telemetry_router
from apps.recognition_api.runtime import RuntimeProfile
from apps.recognition_api.runtime.real_wiring import install_real_parts
from config.models import ModelSettings
from config.security_settings import SecuritySettings
from libs.ml_runtime import ModelIntegrityService
from libs.observability import MetricsService


def create_app(settings: SecuritySettings | None = None, integrity: Any = None) -> FastAPI:
    """
    Builds the application: settings from config/, routers, middleware. Keep it short.
    At start-up (before the first request is served) every model file is checked against its recorded checksum; a changed
    or unlisted model file stops the start, so the service never becomes ready with a tampered model (US-API01-011).
    """
    settings = settings if settings is not None else SecuritySettings.from_environment()
    profile = RuntimeProfile.from_settings(settings)  # production with stand-ins or without services raises StartupRefused here
    if integrity is not None:
        checker = integrity
    else:
        model_dir = ModelSettings().model_dir
        checker = ModelIntegrityService() if model_dir == "models" else ModelIntegrityService(Path(model_dir) / "models.manifest.json", Path(model_dir))

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        checker.verify_all()
        warm = getattr(_app.state, "warm_up", None)
        task = asyncio.create_task(run_in_threadpool(warm.run)) if warm is not None else None  # loads the models in the background; /health/ready says ready after
        yield
        if task is not None and not task.done():
            task.cancel()

    # Live documentation pages only when switched on outside production; production keeps them closed (404).
    docs_on = settings.docs_enabled and settings.environment != "production"
    app = FastAPI(
        title="FaceDetectAPI recognition API",
        docs_url="/docs" if docs_on else None,
        redoc_url="/redoc" if docs_on else None,
        openapi_url="/openapi.json" if docs_on else None,
        lifespan=lifespan,
    )
    ErrorPresenter.register(app)
    app.state.profile = profile
    app.state.metrics = MetricsService()
    app.state.metrics_access = build_access(settings)
    install_real_parts(app, settings, profile)
    original = app.openapi

    def documented() -> dict:
        if app.openapi_schema is None:
            spec = original()
            spec.setdefault("components", {}).setdefault("schemas", {}).setdefault("ErrorBody", {"type": "object", "properties": {"error": {"type": "object"}}})
            enrich(spec)
        return app.openapi_schema

    app.openapi = documented  # type: ignore[method-assign]
    app.include_router(health_router)
    if docs_on:  # the base address shows the interactive page; with the pages closed (production) it stays a plain 404
        @app.get("/", include_in_schema=False)
        async def base_address() -> RedirectResponse:
            return RedirectResponse("/docs")

    app.include_router(metrics_router)
    app.include_router(faces_router, prefix="/v1")
    app.include_router(verify_router, prefix="/v1")
    app.include_router(identify_router, prefix="/v1")
    app.include_router(challenge_router, prefix="/v1")
    app.include_router(challenge_complete_router, prefix="/v1")
    app.include_router(identify_multi_router, prefix="/v1")
    app.include_router(liveness_router, prefix="/v1")
    app.include_router(telemetry_router, prefix="/v1")
    app.include_router(inspect_frame_router, prefix="/v1")
    # Added last = outermost: transport, request id, headers; the body-size limit sits inside them so its refusal carries the request id.
    app.add_middleware(RateLimitHeadersMiddleware)
    app.add_middleware(BodySizeMiddleware, settings=settings)
    app.add_middleware(ProcessingTimeMiddleware)
    app.add_middleware(SecurityHeadersMiddleware)
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(TransportGuardMiddleware, settings=settings)
    app.add_middleware(RequestMetricsMiddleware)
    return app
