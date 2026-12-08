"""
@file     libs/recognition/services/verify_service.py
@module   Device API: recognition
@description
  Verifies one photo vector against one named employee, in one unit of work for the tenant of the key.
  In plain words: only that employee's face is compared; an id of another tenant looks the same as an id that does not exist.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/verify_service.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-07
@contract C-API02-01
@owasp   A01 AC-SEC-API-02-16
"""

from dataclasses import dataclass
from typing import Any

from libs.common import TenantScope
from libs.recognition.errors.user_not_enrolled_exception import UserNotEnrolledException
from libs.recognition.repositories.vector_search.contract import VectorSearchRepository
from libs.recognition.services.decision_service import DecisionService


@dataclass(frozen=True)
class VerifyResult:
    """The result of a verify: named fields only (no vector)."""

    matched: bool
    similarity: float
    threshold_used: float
    request_threshold_used: bool
    request_threshold_changed: bool


class VerifyService:
    """
    @class VerifyService
    @story US-API02-001
    @subtask ST-API02-001-BE-07
    @contract C-API02-01
    @owasp A01 AC-SEC-API-02-16
    In plain words: `verify(...)` returns a `VerifyResult` or raises `UserNotEnrolledException` (the same for an unknown id and an id
    that exists only in another tenant). A non-match is an ordinary result.
    @dependencies UnitOfWorkService, VectorSearchRepository, DecisionService
    Class RTM: US-API02-001 | ST-API02-001-BE-07 | C-API02-01 | A01 AC-SEC-API-02-16
    """

    def __init__(self, unit_of_work: Any, search: VectorSearchRepository, decision: DecisionService | None = None) -> None:
        self._uow, self._search, self._decision = unit_of_work, search, decision or DecisionService()

    async def verify(self, scope: TenantScope, group_id: str, external_user_id: str, vector: tuple[float, ...], site_threshold: float | None,
                     min_threshold: float, request_threshold: float | None = None) -> VerifyResult:
        """
        @method VerifyService.verify
        @story US-API02-001
        Steps 1 to 5 of the LLD. The tenant is the scope's; no vector is returned.
        """
        seen: dict[str, float | None] = {}

        async def compare(session: Any) -> None:
            seen["score"] = await self._compare(session, scope, group_id, external_user_id, vector)

        await self._uow.run(scope, [compare])
        score = seen["score"]
        if score is None:
            raise UserNotEnrolledException()
        d = self._decision.decide(score, site_threshold, min_threshold, request_threshold)
        return VerifyResult(d.matched, score, d.threshold_used, d.request_threshold_used, d.request_threshold_changed)

    async def _compare(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str, vector: tuple[float, ...]) -> float | None:
        """
        @method VerifyService._compare
        @story US-API02-001
        One query bound to the tenant of the scope; another tenant's employee is simply not found.
        """
        return await self._search.similarity_to_employee(session, scope, group_id, external_user_id, vector)
