"""
@file     libs/recognition/services/duplicate_face_service.py
@module   Device API: enrolment
@description
  Finds out whether a face to be enrolled already belongs to another active employee of the same tenant.
  In plain words: one person must not be enrolled under two IDs; the new face is compared with every other face of the tenant, in all groups.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.2.md
@pseudo-source none (R105)
@lld-synced v0.2
@status   built
@story    US-API01-016
@subtask  ST-API01-016-BE-01
@owasp   A01 AC-SEC-API-01-20
"""
from typing import Any

from config.recognition import RecognitionSettings
from libs.common import TenantScope
from libs.recognition.repositories.vector_search.contract import VectorSearchRepository


class DuplicateFaceService:
    """
    @class DuplicateFaceService
    @story US-API01-016
    @subtask ST-API01-016-BE-01
    @owasp A01 AC-SEC-API-01-20
    In plain words: `is_duplicate(scope, group_id, external_user_id, vector)` is True when another active employee of the scope's tenant has a current face at
    or above the duplicate threshold (0.52 by default). The same employee in the same group is never "another" one, so a new photo of a person replaces the old
    one as before. With the check switched off (`duplicate_check_enabled` False) it is always False. It never says who the other employee is.
    @dependencies UnitOfWorkService, VectorSearchRepository, RecognitionSettings
    Class RTM: US-API01-016 | ST-API01-016-BE-01 | no contract | A01 AC-SEC-API-01-20
    """

    def __init__(self, unit_of_work: Any, search: VectorSearchRepository, settings: RecognitionSettings | None = None) -> None:
        self._uow, self._search, self._s = unit_of_work, search, settings or RecognitionSettings()

    async def is_duplicate(self, scope: TenantScope, group_id: str, external_user_id: str, vector: tuple[float, ...]) -> bool:
        """
        @method DuplicateFaceService.is_duplicate
        @story US-API01-016
        One query bound to the tenant of the scope; another tenant's faces are never read.
        """
        if not self._s.duplicate_check_enabled:
            return False
        seen: dict[str, Any] = {}

        async def look(session: Any) -> None:
            seen["other"] = await self._search.nearest_other(session, scope, group_id, external_user_id, vector)

        await self._uow.run(scope, [look])
        other = seen.get("other")
        return other is not None and other.similarity >= self._s.duplicate_threshold
