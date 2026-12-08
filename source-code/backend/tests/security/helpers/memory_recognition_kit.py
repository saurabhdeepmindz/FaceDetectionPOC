"""
@file     tests/security/helpers/memory_recognition_kit.py
@module   Device API: recognition
@description
  In-memory stand-ins for the recognition tests: a search store scoped by tenant, and a verify service builder.
  In plain words: test data only.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/tests/security/helpers/memory_recognition_kit.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-09
"""

from libs.recognition import Candidate, VerifyService
from tests.security.helpers.memory_enrollment_kit import MemoryUnitOfWork


class MemorySearch:
    """Faces by (tenant, group, external id); similarity is the dot product of unit-length test vectors."""

    def __init__(self) -> None:
        self.faces: dict[tuple, tuple[float, ...]] = {}
        self.calls: list[tuple] = []

    def add(self, tenant_id: str, group_id: str, external_user_id: str, vector: tuple[float, ...]) -> None:
        self.faces[(tenant_id, group_id, external_user_id)] = vector

    async def similarity_to_employee(self, session, scope, group_id, external_user_id, vector):
        self.calls.append((scope.tenant_id, group_id, external_user_id))
        stored = self.faces.get((scope.tenant_id, group_id, external_user_id))
        return None if stored is None else max(0.0, min(1.0, sum(a * b for a, b in zip(stored, vector, strict=True))))

    async def nearest(self, session, scope, group_id, vector, top_k, exact):
        rows = [(e, sum(a * b for a, b in zip(v, vector, strict=True))) for (t, g, e), v in self.faces.items() if t == scope.tenant_id and g == group_id]
        return [Candidate(e, e, s) for e, s in sorted(rows, key=lambda r: -r[1])[:top_k]]


def verify_service() -> tuple[VerifyService, MemorySearch, MemoryUnitOfWork]:
    search = MemorySearch()
    uow = MemoryUnitOfWork()
    return VerifyService(uow, search), search, uow
