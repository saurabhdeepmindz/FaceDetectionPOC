"""
@file     libs/telemetry/repositories/platform_dashboard_read/__init__.py
@module   Platform dashboard
@description
  The door of the platform dashboard read.
  In plain words: the contract, the PostgreSQL version and the test fake.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020
@subtask  ST-PLT03-020-BE-05
"""
from libs.telemetry.repositories.platform_dashboard_read.contract import (
    ROAMING_REASONS,
    PlatformDashboardReadRepository,
    PlatformExtras,
    PlatformFigures,
    PlatformWindow,
    TenantChoice,
    TenantFigures,
)
from libs.telemetry.repositories.platform_dashboard_read.database import PlatformDashboardReadDatabaseRepository

__all__ = ["PlatformDashboardReadDatabaseRepository", "PlatformDashboardReadRepository", "PlatformExtras", "PlatformFigures", "PlatformWindow", "ROAMING_REASONS", "TenantChoice", "TenantFigures"]
