"""
@file     apps/recognition_api/runtime/real_wiring.py
@module   Platform runtime
@description
  Puts the real parts that exist today on `app.state`: the Redis rate limiter, the database tenant gate and the tenant limits (per-tenant request limit, monthly allowance, capability switches).
  In plain words: with REDIS_URL set the key limit is counted in Redis; with DATABASE_URL set the tenant gate reads the tenants table.
  A part that has no real version yet (key check, pipelines, log, usage) is NOT installed, so its routes answer 503 (fail closed),
  and its name is listed in `app.state.wiring_gaps` and in the health detail for the operator.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 89, HLD WV-51)
@lld-synced v0.1
@status   built
@story    US-API01-011
@subtask  ST-API01-011-BE-06
"""
from typing import Any

from fastapi import FastAPI

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.runtime.real_guards import install_guards
from apps.recognition_api.runtime.runtime_profile import RuntimeProfile
from apps.recognition_api.runtime.telemetry_wiring import build_accuracy, build_dashboard
from config.security_settings import SecuritySettings
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.cache import RateLimitService, RedisCacheStoreService
from libs.common import ClockService
from libs.database import UnitOfWorkService, create_session_factory
from libs.devices import DeviceLimitReader, DeviceStoreDatabaseRepository
from libs.employees import EmployeeErasureDatabaseRepository, EmployeeErasureService
from libs.pipeline import CheckLogDatabaseRepository
from libs.tenants import (
    AllowanceService,
    DatabaseTenantLimits,
    DatabaseTenantStatus,
    EffectiveLimitService,
    FeatureCheckService,
    TenantGateService,
)
from libs.usage import UsageCounterDatabaseRepository

GAPS: tuple[str, ...] = ()


def install_real_parts(app: FastAPI, settings: SecuritySettings, profile: RuntimeProfile) -> None:
    """Installs what exists; names what is missing."""
    if profile.redis and settings.redis_url is not None:
        store = RedisCacheStoreService.from_url(settings.redis_url.get_secret_value(), settings.tls_ca_file)
        app.state.cache_store = store
        app.state.rate_limiter = RateLimitDependency(RateLimitService(store, settings), settings)
    if profile.database and settings.database_url is not None:
        factory = create_session_factory(settings.database_url.get_secret_value(), settings.database_ssl_mode, settings.tls_ca_file)
        app.state.session_factory = factory
        app.state.tenant_gate = TenantGateService(DatabaseTenantStatus(factory))
        app.state.check_log = CheckLogDatabaseRepository(factory)
        app.state.usage_counter = UsageCounterDatabaseRepository(factory)
        app.state.unit_of_work = UnitOfWorkService(factory)
        app.state.dashboard = build_dashboard(factory)
        audit_writer = None
        if settings.audit_hmac_key is not None:
            writer = SessionAuditWriter(factory, AuditChainService(settings), ClockService())

            async def audit_writer(actor: Any, tenant: Any, event: str, details: dict[str, Any]) -> None:
                await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

        app.state.accuracy = build_accuracy(factory, audit_writer)
        if settings.audit_hmac_key is not None:
            app.state.erasure = EmployeeErasureService(app.state.unit_of_work, EmployeeErasureDatabaseRepository,
                                                       SessionAuditWriter(factory, AuditChainService(settings), ClockService()))
        reader = DatabaseTenantLimits(factory)
        effective = EffectiveLimitService(reader)
        app.state.tenant_limits = effective
        app.state.allowance = AllowanceService(effective, reader, settings.enforce_monthly_allowance)
        app.state.feature_check = FeatureCheckService(effective)
        if profile.redis and settings.redis_url is not None:
            app.state.rate_limiter = RateLimitDependency(RateLimitService(app.state.cache_store, settings), settings, limits=effective, device_limits=DeviceLimitReader(factory, DeviceStoreDatabaseRepository))
        if profile.redis and settings.audit_hmac_key is not None:
            install_guards(app, settings, factory, app.state.cache_store)
    from apps.recognition_api.runtime.pipeline_wiring import install_pipelines

    install_pipelines(app, settings)
    app.state.wiring_gaps = list(GAPS)
