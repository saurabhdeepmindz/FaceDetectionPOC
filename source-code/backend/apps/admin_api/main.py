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

from apps.admin_api.composition import (
    AuthComposition,
    BulkUploadsComposition,
    EmployeesComposition,
    KeysComposition,
    SitesComposition,
    TenantComposition,
)
from apps.admin_api.middleware.admin_body_size_middleware import AdminBodySizeMiddleware
from apps.admin_api.middleware.origin_allow_list_middleware import OriginAllowListMiddleware
from apps.admin_api.middleware.request_id_middleware import RequestIdMiddleware
from apps.admin_api.middleware.security_headers_middleware import SecurityHeadersMiddleware
from apps.admin_api.middleware.transport_guard_middleware import TransportGuardMiddleware
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from config.security_settings import SecuritySettings
from libs.database import create_session_factory


def create_app(settings: SecuritySettings | None = None, factory: Any = None, cache: Any = None, mail: Any = None) -> FastAPI:
    """
    Builds the application: settings from config/, routers, middleware. Keep it short.
    The sign-in and credential routes are attached when a platform database link is set (or a session factory is handed in).
    """
    settings = settings if settings is not None else SecuritySettings.from_environment()
    # Live documentation pages only when switched on outside production; production keeps them closed (404).
    docs_on = settings.docs_enabled and settings.environment != "production"
    workers: list[Any] = []

    @contextlib.asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        # The bulk upload worker runs beside the API; with no enrolment pipeline installed it takes nothing and the jobs stay queued.
        stop = asyncio.Event()
        tasks = [asyncio.create_task(w.run_forever(stop)) for w in workers]
        try:
            yield
        finally:
            stop.set()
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
    link = settings.platform_database_url
    if factory is None and link is not None:
        factory = create_session_factory(link.get_secret_value())
    if factory is not None:
        auth = AuthComposition(settings, factory, cache, mail=mail)

        def pipeline_of() -> Any:
            return getattr(app.state, "enrolment_pipeline", None)

        tenants = TenantComposition(settings, factory, auth.principal_of, mail=mail)
        bulk = BulkUploadsComposition(settings, factory, auth.principal_of, pipeline_of=pipeline_of)
        for router in [*auth.routers(), *tenants.routers(), *KeysComposition(settings, factory, auth.principal_of, auth.cache).routers(), *SitesComposition(settings, factory, auth.principal_of).routers(), *EmployeesComposition(settings, factory, auth.principal_of, pipeline_of=pipeline_of).routers(), *bulk.routers()]:
            app.include_router(router)
        workers.append(bulk.worker())
        workers.append(tenants.allowance_job())
    # Added last = outermost: transport, request id, headers, then the allowed console origin.
    app.add_middleware(AdminBodySizeMiddleware, settings=settings)
    app.add_middleware(OriginAllowListMiddleware, settings=settings)
    app.add_middleware(SecurityHeadersMiddleware)
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(TransportGuardMiddleware, settings=settings)
    return app
