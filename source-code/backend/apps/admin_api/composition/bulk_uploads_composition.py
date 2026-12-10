"""
@file     apps/admin_api/composition/bulk_uploads_composition.py
@module   Admin API
@description
  Builds the bulk upload routes and the worker of the console.
  In plain words: one unit of work per call; the secret cipher is made on first use; the worker reads the enrolment pipeline when it runs, so with none installed the jobs stay queued.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-05
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.bulk_uploads import build_bulk_uploads_router
from config.security_settings import SecuritySettings
from libs.audit import AuditChainService, SessionAuditWriter
from libs.bulk_upload import (
    BulkEnrolWorker,
    BulkUploadService,
    HeldPhotoPurgeService,
    UploadJobDatabaseRepository,
)
from libs.common import ClockService, Principal, SecretCipherService
from libs.database import (
    IdempotencyGuard,
    IdempotencyKeyDatabaseRepository,
    IdempotencyService,
    PerCallRepositoryService,
    UnitOfWorkService,
)


class LazyCipher:
    """Makes the secret cipher on first use, so an app without a cipher key still starts (a bulk upload then fails closed)."""

    def __init__(self, settings: SecuritySettings) -> None:
        self._settings, self._cipher = settings, None

    def _get(self) -> SecretCipherService:
        if self._cipher is None:
            self._cipher = SecretCipherService(self._settings)
        return self._cipher

    def encrypt(self, plain: str, context: str = "") -> str:
        return self._get().encrypt(plain, context)

    def decrypt(self, blob: str, context: str = "") -> str:
        return self._get().decrypt(blob, context)


class BulkUploadsComposition:
    """
    @class BulkUploadsComposition
    @story US-TEN03-003, US-TEN03-004
    @subtask ST-TEN03-003-BE-06
    @contract C-TEN03-03
    @owasp A01 A02 A04 AC-SEC-TEN-10-02
    In plain words: `routers()` gives the router; `worker()` gives the worker that the app runs in the background.
    @dependencies BulkUploadService, BulkEnrolWorker, UnitOfWorkService
    Class RTM: US-TEN03-003, US-TEN03-004 | ST-TEN03-003-BE-06 | C-TEN03-03 | A01 A02 A04 AC-SEC-TEN-10-02
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None,
                 pipeline_of: Callable[[], Any] | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()
        self._pipeline_of = pipeline_of or (lambda: None)
        self._audit = SessionAuditWriter(factory, AuditChainService(settings), self._clock)
        self._cipher = LazyCipher(settings)

    def routers(self) -> list[APIRouter]:
        guard = IdempotencyGuard(IdempotencyService(PerCallRepositoryService(self._factory, IdempotencyKeyDatabaseRepository), self._clock))
        service = BulkUploadService(UnitOfWorkService(self._factory), UploadJobDatabaseRepository, self._cipher, self._audit)
        return [build_bulk_uploads_router(service, self._principal_of, guard)]

    def purge_job(self) -> HeldPhotoPurgeService:
        """The hourly job that removes the photos of a bulk upload left unfinished for the days of the setting held_photo_days (7 by default), to run beside the API."""
        return HeldPhotoPurgeService(UnitOfWorkService(self._factory), UploadJobDatabaseRepository, PerCallRepositoryService(self._factory, UploadJobDatabaseRepository), self._audit, self._clock, self._settings.held_photo_days)

    def worker(self) -> BulkEnrolWorker:
        return BulkEnrolWorker(UnitOfWorkService(self._factory), UploadJobDatabaseRepository, PerCallRepositoryService(self._factory, UploadJobDatabaseRepository),
                               self._pipeline_of, self._cipher, self._audit)
