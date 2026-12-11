"""
@file     apps/recognition_api/runtime/real_guards.py
@module   Platform runtime
@description
  Builds the key-check chain on the real parts: key table, key cache and failed-key counter in Redis, refusals into the audit table.
  In plain words: a request key is looked up in the database (a cache hit is still compared with the full hash), a wrong key counts against its
  source, a refusal is logged and audited. The enrol key needs the enroll scope; the other calls need recognize.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 90)
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-02
"""
import logging

from fastapi import FastAPI

from apps.recognition_api.dependencies.api_key_dependency import ApiKeyDependency
from config.security_settings import SecuritySettings
from libs.access import (
    AccessGuardService,
    ApiKeyAuthenticationService,
    FailedKeyGuardService,
    RefusalRecorderService,
    RolePermissionPolicy,
)
from libs.api_keys import DatabaseKeyLookup, KeyVerificationService
from libs.audit import AuditChainService, SessionAuditWriter
from libs.cache import KeyCacheService
from libs.common import ClockService
from libs.devices import ChainedKeyLookup, DeviceKeyLookup, DeviceSigningService, DeviceStoreDatabaseRepository
from libs.observability import MetricsService, SecurityLogService, StdoutLogSink

PERMISSION = {"enroll_guard": "enroll", "verify_guard": "recognize", "identify_guard": "recognize",
              "challenge_guard": "recognize", "liveness_guard": "recognize", "inspect_guard": "recognize", "telemetry_guard": "recognize", "erase_guard": "erase"}
log = logging.getLogger("fdapi.security")


def install_guards(app: FastAPI, settings: SecuritySettings, factory, store) -> None:
    """Installs one ApiKeyDependency for each guard name the routes read from app.state."""
    recorder = RefusalRecorderService(SecurityLogService(StdoutLogSink()), SessionAuditWriter(factory, AuditChainService(settings), ClockService()), getattr(app.state, "metrics", None) or MetricsService())
    auth = ApiKeyAuthenticationService(KeyVerificationService(ChainedKeyLookup(DatabaseKeyLookup(factory), DeviceKeyLookup(factory, DeviceStoreDatabaseRepository))), KeyCacheService(store))
    inner = AccessGuardService(auth, auth, RolePermissionPolicy(), recorder)
    chain = FailedKeyGuardService(inner, store, lambda alert: log.warning("failed-key burst %s", alert))
    key = settings.audit_hmac_key
    signed = None if key is None else DeviceSigningService(key.get_secret_value().encode("utf-8"), DeviceKeyLookup(factory, DeviceStoreDatabaseRepository))
    for name, permission in PERMISSION.items():
        setattr(app.state, name, ApiKeyDependency(chain, permission, signed, inner.refuse))
