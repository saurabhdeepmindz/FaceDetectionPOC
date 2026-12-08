"""
@file     tests/security/helpers/memory_rate_limiter.py
@module   Device API: enrolment
@description
  A real per-key limiter over an in-memory store, for route tests.
  In plain words: `limiter(limit)` returns what the app keeps in `app.state.rate_limiter`.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/helpers/memory_rate_limiter.py
@lld-synced v0.1
@status   built
@story    US-API01-008
@subtask  ST-API01-008-BE-02
"""
from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from config.security_settings import SecuritySettings
from libs.cache import InMemoryCacheStore, RateLimitService


def limiter(per_minute: int = 600) -> RateLimitDependency:
    settings = SecuritySettings(environment="test", rate_limit_per_minute=per_minute)
    return RateLimitDependency(RateLimitService(InMemoryCacheStore(), settings), settings)


class ActiveTenants:
    """A tenant status reader for route tests: every tenant is active unless named in `blocked` (with its status)."""

    def __init__(self, blocked: dict | None = None, sandboxes: set | None = None) -> None:
        self.blocked, self.sandboxes = blocked or {}, sandboxes or set()

    async def describe(self, tenant_id):
        from libs.tenants import TenantState

        status = self.blocked.get(tenant_id, "active")
        return TenantState(status, tenant_id in self.sandboxes)


def tenant_gate(blocked: dict | None = None, sandboxes: set | None = None):
    from libs.tenants import TenantGateService

    return TenantGateService(ActiveTenants(blocked, sandboxes))
