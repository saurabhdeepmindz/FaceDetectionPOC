"""
@file     libs/recognition/repositories/vector_search/contract.py
@module   Device API: recognition
@description
  The contract of the vector search: the nearest faces of a group, and the similarity to one named employee.
  In plain words: a search stays inside the tenant and group; only ids and scores come back, never vectors.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/contract.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-02
"""

from dataclasses import dataclass
from typing import Any, Protocol

from libs.common import TenantScope


@dataclass(frozen=True)
class Candidate:
    """One search hit: the employee and the similarity (0.0 to 1.0). No vector."""

    employee_id: str
    external_user_id: str
    similarity: float


class VectorSearchRepository(Protocol):
    """
    @class VectorSearchRepository
    @story US-API02-004
    @subtask ST-API02-004-BE-02
    In plain words: `nearest` returns up to `top_k` candidates of the group, best first; `similarity_to_employee` returns the similarity to
    the one current template of an active employee, or None when there is no such employee in the tenant and group; `nearest_other` (R105) returns the closest current template of any other active employee of the whole tenant (every group), or None.
    @dependencies TenantScope
    Class RTM: US-API02-004 | ST-API02-004-BE-02 | no contract
    """

    async def nearest(self, session: Any, scope: TenantScope, group_id: str, vector: tuple[float, ...], top_k: int, exact: bool) -> list[Candidate]: ...

    async def nearest_other(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str, vector: tuple[float, ...]) -> Candidate | None: ...
    async def similarity_to_employee(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str,
                                     vector: tuple[float, ...]) -> float | None: ...
