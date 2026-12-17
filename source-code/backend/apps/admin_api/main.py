"""
@file    main.py
@module  admin_api
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@lld     EPIC-SEC-01
@status  built
@story   US-SEC01-026
@subtask ST-SEC01-026-BE-05
In plain words: builds the application. The security layers are put in order here: the first line of
`create_app` is the outermost layer (secure transport), then the request id, then the response headers,
and the standard failure body is registered for every kind of error. No documentation page is served.
"""
import asyncio
import contextlib
from collections.abc import AsyncIterator
from typing import Any

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from starlette.concurrency import run_in_threadpool

from apps.admin_api.composition import (
    AuthComposition,
    AuthSettingsComposition,
    BulkUploadsComposition,
    DashboardComposition,
    DevicesComposition,
    EmployeesComposition,
    EnrolmentComposition,
    KeysComposition,
    LogsComposition,
    ModelsComposition,
    ParametersComposition,
    PolicyComposition,
    SitesComposition,
    TenantComposition,
    UsageComposition,
)
from apps.admin_api.middleware.admin_body_size_middleware import AdminBodySizeMiddleware
from apps.admin_api.middleware.origin_allow_list_middleware import OriginAllowListMiddleware
from apps.admin_api.middleware.request_id_middleware import RequestIdMiddleware
from apps.admin_api.middleware.request_metrics_middleware import RequestMetricsMiddleware
from apps.admin_api.middleware.security_headers_middleware import SecurityHeadersMiddleware
from apps.admin_api.middleware.transport_guard_middleware import TransportGuardMiddleware
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.health import build_health_router
from apps.admin_api.routers.health.metrics_router import build_access
from apps.admin_api.routers.health.metrics_router import router as metrics_router
from config.security_settings import SecuritySettings
from libs.cache import RedisCacheStoreService
from libs.database import create_session_factory
from libs.observability import MetricsService, PingDatabaseRepository, ReadinessService


def _cache_probe(store: Any) -> Any:
    """A readiness check that the cache answers (run off the event loop)."""

    async def probe() -> None:
        await run_in_threadpool(store.get, "readiness-probe")

    return probe


def create_app(settings: SecuritySettings | None = None, factory: Any = None, cache: Any = None, mail: Any = None) -> FastAPI:
    """
    Builds the application: settings from config/, routers, middleware. Keep it short.
    The sign-in and credential routes are attached when a platform database link is set (or a session factory is handed in).
    """
    settings = settings if settings is not None else SecuritySettings.from_environment()
    # Live documentation pages only when switched on outside production; production keeps them closed (404).
    docs_on = settings.docs_enabled and settings.environment != "production"
    workers: list[Any] = []
    warm_ups: list[Any] = []

    @contextlib.asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        # The bulk upload worker runs beside the API; with no enrolment pipeline installed it takes nothing and the jobs stay queued.
        stop = asyncio.Event()
        tasks = [asyncio.create_task(w.run_forever(stop)) for w in workers]
        warm_tasks = [asyncio.create_task(run_in_threadpool(fn)) for fn in warm_ups]
        try:
            yield
        finally:
            stop.set()
            for task in warm_tasks:
                if not task.done():
                    task.cancel()
            for task in tasks:
                await task

    app = FastAPI(
        lifespan=lifespan,
        title="FaceDetectAPI admin API",
        docs_url="/docs" if docs_on else None,
        redoc_url="/redoc" if docs_on else None,
        openapi_url="/openapi.json" if docs_on else None,
    )
    ErrorPresenter.register(app)
    app.include_router(build_health_router())
    if docs_on:  # the base address shows the interactive page; with the pages closed (production) it stays a plain 404
        @app.get("/", include_in_schema=False)
        async def base_address() -> RedirectResponse:
            return RedirectResponse("/docs")

    app.include_router(metrics_router)
    app.state.metrics = MetricsService()
    app.state.metrics_access = build_access(settings)
    link = settings.platform_database_url
    if factory is None and link is not None:
        factory = create_session_factory(link.get_secret_value(), settings.database_ssl_mode, settings.tls_ca_file)
    if cache is None and settings.redis_url is not None:
        # Shared state: the sign-in limits and the revoked-key marks live in Redis, so a restart forgets nothing and the device API sees a revoked key.
        cache = RedisCacheStoreService.from_url(settings.redis_url.get_secret_value(), settings.tls_ca_file)
    probes: dict[str, Any] = {}
    if factory is not None:
        probes["database"] = PingDatabaseRepository(factory).ping
    if cache is not None:
        probes["cache"] = _cache_probe(cache)
    app.state.readiness = ReadinessService(probes)
    if factory is not None:
        auth = AuthComposition(settings, factory, cache, mail=mail)
        pipeline, warm_up = EnrolmentComposition(settings, factory, cache, app.state.metrics).build()
        if pipeline is not None:
            app.state.enrolment_pipeline = pipeline
        if warm_up is not None:
            warm_ups.append(warm_up)

        def pipeline_of() -> Any:
            return getattr(app.state, "enrolment_pipeline", None)

        tenants = TenantComposition(settings, factory, auth.principal_of, mail=mail)
        bulk = BulkUploadsComposition(settings, factory, auth.principal_of, pipeline_of=pipeline_of)
        for router in [*auth.routers(), *tenants.routers(), *KeysComposition(settings, factory, auth.principal_of, auth.cache).routers(), *SitesComposition(settings, factory, auth.principal_of).routers(), *EmployeesComposition(settings, factory, auth.principal_of, pipeline_of=pipeline_of).routers(), *bulk.routers(), *UsageComposition(settings, factory, auth.principal_of).routers(), *ModelsComposition(settings, auth.principal_of).routers(), *LogsComposition(settings, factory, auth.principal_of).routers(), *PolicyComposition(settings, factory, auth.principal_of).routers(), *DashboardComposition(settings, factory, auth.principal_of).routers(), *ParametersComposition(settings, factory, auth.principal_of).routers(), *DevicesComposition(settings, factory, auth.principal_of, auth.cache).routers(), *AuthSettingsComposition(settings, factory, auth.principal_of).routers()]:
            app.include_router(router)
        workers.append(bulk.worker())
        workers.append(bulk.purge_job())
        workers.append(tenants.allowance_job())
        if (purge := tenants.purge_job()) is not None:
            workers.append(purge)
        workers.append(ParametersComposition(settings, factory, auth.principal_of).expiry_job())
        workers.append(DashboardComposition(settings, factory, auth.principal_of).report_worker())  # R120: builds queued reports, makes scheduled ones, empties old ones
    # Added last = outermost: transport, request id, headers, then the allowed console origin.
    app.add_middleware(AdminBodySizeMiddleware, settings=settings)
    app.add_middleware(OriginAllowListMiddleware, settings=settings)
    app.add_middleware(SecurityHeadersMiddleware)
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(TransportGuardMiddleware, settings=settings)
    app.add_middleware(RequestMetricsMiddleware)
    return app
