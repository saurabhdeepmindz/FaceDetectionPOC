"""
@file     libs/recognition/services/identify_service.py
@module   Device API: recognition
@description
  Identifies a person in one group: the nearest faces of the group, the best one compared with the threshold; the matched person is named only when the threshold is reached.
  In plain words: the search stays in the tenant and group of the key; only ids and scores come back.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/identify_service.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-04
@contract C-API02-02
"""

from dataclasses import dataclass, field
from typing import Any

from config.recognition import RecognitionSettings
from libs.common import TenantScope
from libs.recognition.policies.search_mode_policy import SearchModePolicy
from libs.recognition.repositories.vector_search.contract import Candidate, VectorSearchRepository
from libs.recognition.services.decision_service import DecisionService
from libs.recognition.services.group_size_service import GroupSizeService

_SETTINGS = RecognitionSettings()
DEFAULT_TOP_K, MIN_TOP_K, MAX_TOP_K = _SETTINGS.top_k_default, 1, _SETTINGS.top_k_limit


@dataclass(frozen=True)
class IdentifyResult:
    """The result of an identify: the decision, the threshold used and the ranked candidates (ids and scores, no vectors)."""

    matched: bool
    threshold_used: float
    request_threshold_used: bool
    request_threshold_changed: bool
    candidates: list[dict] = field(default_factory=list)
    ambiguous: bool = False  # R108: matched, but the second best face is within the margin of the best (a look-alike or a double enrolment)


class IdentifyService:
    """
    @class IdentifyService
    @story US-API02-003
    @subtask ST-API02-003-BE-04
    @contract C-API02-02
    In plain words: `identify(...)` returns an `IdentifyResult`. Each candidate carries the tenant and group of the search, so the
    presenter can check them again.
    @dependencies UnitOfWorkService, VectorSearchRepository, GroupSizeService, SearchModePolicy, DecisionService
    Class RTM: US-API02-003 | ST-API02-003-BE-04 | C-API02-02
    """

    def __init__(self, unit_of_work: Any, search: VectorSearchRepository, sizes: GroupSizeService, modes: SearchModePolicy | None = None,
                 decision: DecisionService | None = None) -> None:
        self._uow, self._search, self._sizes = unit_of_work, search, sizes
        self._modes, self._decision = modes or SearchModePolicy(), decision or DecisionService()

    async def identify(self, scope: TenantScope, group_id: str, vector: tuple[float, ...], top_k: int | None, site_threshold: float | None,
                       min_threshold: float, request_threshold: float | None = None) -> IdentifyResult:
        """
        @method IdentifyService.identify
        @story US-API02-003
        Steps 1 to 7 of the LLD (the reply is shaped by the presenter).
        """
        k = DEFAULT_TOP_K if top_k is None else max(MIN_TOP_K, min(int(top_k), MAX_TOP_K))
        margin = _SETTINGS.ambiguous_margin
        asked = max(k, 2) if margin > 0 else k  # the runner-up is needed to tell whether the match is ambiguous, even for top_k 1
        exact = self._modes.choose(await self._sizes.count(scope.tenant_id or "", group_id)) == "exact"
        found: dict[str, list[Candidate]] = {}

        async def search(session: Any) -> None:
            found["rows"] = await self._search.nearest(session, scope, group_id, vector, asked, exact)

        await self._uow.run(scope, [search])
        every = sorted(found["rows"], key=lambda c: -c.similarity)[:asked]
        ranked = every[:k]
        best = self._best(ranked)
        d = self._decision.decide(best.similarity if best else 0.0, site_threshold, min_threshold, request_threshold)
        rows = [{"tenant_id": scope.tenant_id, "group_id": group_id, "external_user_id": c.external_user_id, "similarity": c.similarity} for c in ranked]
        matched = bool(best) and d.matched
        ambiguous = matched and margin > 0 and len(every) > 1 and (every[0].similarity - every[1].similarity) < margin
        return IdentifyResult(matched, d.threshold_used, d.request_threshold_used, d.request_threshold_changed, rows, ambiguous)

    @staticmethod
    def _best(ranked: list[Candidate]) -> Candidate | None:
        """
        @method IdentifyService._best
        @story US-API02-003
        The best candidate, or None when the group has no face.
        """
        return ranked[0] if ranked else None
