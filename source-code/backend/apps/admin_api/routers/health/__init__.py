"""
@file     apps/admin_api/routers/health/__init__.py
@module   Operations
@description  The liveness route of the admin API.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API08-001
@subtask  ST-API08-001-BE-09
@contract none
@owasp    A05
"""
from apps.admin_api.routers.health.health_router import build_health_router

__all__ = ["build_health_router"]
