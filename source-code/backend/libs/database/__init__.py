"""
@file    __init__.py
@module  database
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
# The public door of the library: what other code may use.
from libs.database.models.idempotency_key_model import IdempotencyKeyModel
from libs.database.repositories.idempotency_key import (
    IdempotencyKeyDatabaseRepository,
    IdempotencyKeyRepository,
)
from libs.database.services.idempotency_guard_service import IdempotencyGuard
from libs.database.services.idempotency_service import (
    IdempotencyOutcome,
    IdempotencyRecord,
    IdempotencyService,
)
from libs.database.services.per_call_repository_service import PerCallRepositoryService
from libs.database.services.safe_query_service import LIKE_ESCAPE, SafeQueryService
from libs.database.services.session_factory_service import create_session_factory, tls_context_of
from libs.database.services.tenant_context_service import TenantContextService
from libs.database.services.tenant_scoped_query_service import TenantScopedQueryService
from libs.database.services.unit_of_work_service import UnitOfWorkService

__all__ = ['LIKE_ESCAPE', 'IdempotencyGuard', 'IdempotencyKeyDatabaseRepository', 'IdempotencyKeyModel', 'IdempotencyKeyRepository', 'IdempotencyOutcome', 'IdempotencyRecord', 'IdempotencyService', 'PerCallRepositoryService', 'SafeQueryService', 'TenantContextService', 'TenantScopedQueryService', 'UnitOfWorkService', 'create_session_factory', 'tls_context_of']
