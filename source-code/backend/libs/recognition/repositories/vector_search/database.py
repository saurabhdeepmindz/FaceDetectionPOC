"""
@file     libs/recognition/repositories/vector_search/database.py
@module   Device API: recognition
@description
  The PostgreSQL vector search: cosine similarity over the current templates of active employees, filtered by tenant and group.
  In plain words: the filter is always in the query, and row-level security is the second lock.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/database.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-03
@owasp   A01 AC-SEC-API-02-20
"""

from typing import Any

from sqlalchemy import text

from config.recognition import RecognitionSettings
from libs.common import TenantScope
from libs.recognition.repositories.vector_search.contract import Candidate

_SETTINGS = RecognitionSettings()
MAX_TOP_K = _SETTINGS.top_k_limit
EF_SEARCH = _SETTINGS.ef_search
# Table and column names follow the data design of the enrolment LLD (6.3); the migration that creates them is a later card.
NEAREST_SQL = text(
    "SELECT e.id, e.external_user_id, 1 - (t.embedding <=> CAST(:vector AS vector)) AS similarity "
    "FROM face_templates t JOIN employees e ON e.id = t.employee_id "
    "WHERE t.tenant_id = :tenant_id AND e.tenant_id = :tenant_id AND e.group_id = :group_id "
    "AND t.is_current AND e.is_active "
    "ORDER BY t.embedding <=> CAST(:vector AS vector) LIMIT :top_k")
# Index search: the nearest faces of the tenant are read first (one table, so the HNSW index is used), then the group and the active flag are
# checked on that pool. If the pool holds fewer than top_k people of the group, it grows; the last step is the exact query above.
POOL_SQL = text(
    "WITH near AS MATERIALIZED (SELECT t.employee_id, t.embedding <=> CAST(:vector AS vector) AS distance FROM face_templates t "
    "WHERE t.tenant_id = :tenant_id AND t.is_current ORDER BY t.embedding <=> CAST(:vector AS vector) LIMIT :pool) "
    "SELECT m.id, m.external_user_id, 1 - m.distance AS similarity, c.size AS pool_size "
    "FROM (SELECT count(*) AS size FROM near) c LEFT JOIN LATERAL ("
    "SELECT e.id, e.external_user_id, n.distance FROM near n JOIN employees e ON e.id = n.employee_id "
    "WHERE e.tenant_id = :tenant_id AND e.group_id = :group_id AND e.is_active ORDER BY n.distance LIMIT :top_k) m ON true")
ONE_SQL = text(
    "SELECT 1 - (t.embedding <=> CAST(:vector AS vector)) AS similarity "
    "FROM face_templates t JOIN employees e ON e.id = t.employee_id "
    "WHERE t.tenant_id = :tenant_id AND e.tenant_id = :tenant_id AND e.group_id = :group_id "
    "AND e.external_user_id = :external_user_id AND t.is_current AND e.is_active")
OTHER_SQL = text(
    "SELECT e.id, e.external_user_id, 1 - (t.embedding <=> CAST(:vector AS vector)) AS similarity "
    "FROM face_templates t JOIN employees e ON e.id = t.employee_id "
    "WHERE t.tenant_id = :tenant_id AND e.tenant_id = :tenant_id AND t.is_current AND e.is_active "
    "AND NOT (e.group_id = :group_id AND e.external_user_id = :external_user_id) "
    "ORDER BY t.embedding <=> CAST(:vector AS vector) LIMIT 1")
SIZE_SQL = text(
    "SELECT count(*) FROM face_templates t JOIN employees e ON e.id = t.employee_id "
    "WHERE t.tenant_id = :tenant_id AND e.tenant_id = :tenant_id AND e.group_id = :group_id AND t.is_current AND e.is_active")
INDEX_OPTIONS = (text(f"SET LOCAL hnsw.ef_search = {EF_SEARCH}"), text("SET LOCAL hnsw.iterative_scan = strict_order"))
EXACT_OPTIONS = (text("SET LOCAL enable_indexscan = off"),)


def vector_text(vector: tuple[float, ...]) -> str:
    """The pgvector text form `[a,b,c]`; every item must be a finite number."""
    if not vector or any(isinstance(x, bool) or not isinstance(x, int | float) or x != x or abs(x) == float("inf") for x in vector):
        raise ValueError("the vector must be a list of finite numbers")
    return "[" + ",".join(repr(float(x)) for x in vector) + "]"


class DatabaseVectorSearchRepository:
    """
    @class DatabaseVectorSearchRepository
    @story US-API02-004
    @subtask ST-API02-004-BE-03
    @owasp A01 AC-SEC-API-02-20
    In plain words: runs the two queries with bound values only; the tenant comes from the scope, never from the caller's data.
    @dependencies TenantScope
    Class RTM: US-API02-004 | ST-API02-004-BE-03 | no contract | A01 AC-SEC-API-02-20
    """

    async def nearest(self, session: Any, scope: TenantScope, group_id: str, vector: tuple[float, ...], top_k: int, exact: bool) -> list[Candidate]:
        """
        @method DatabaseVectorSearchRepository.nearest
        @story US-API02-004
        Sets the search options inside the transaction, then runs the filtered query; `top_k` is held to 1 to 10.
        """
        await self._set_search_options(session, exact)
        params = {"vector": vector_text(vector), "tenant_id": self._tenant(scope), "group_id": group_id, "top_k": max(1, min(int(top_k), MAX_TOP_K))}
        rows = await self._by_pool(session, params) if not exact else None
        if rows is None:
            rows = (await session.execute(NEAREST_SQL, params)).all()
        return [Candidate(str(r[0]), str(r[1]), _unit(r[2])) for r in rows]

    @staticmethod
    async def _by_pool(session: Any, params: dict) -> list | None:
        """
        @method DatabaseVectorSearchRepository._by_pool
        @story US-API02-004
        Reads the pool of nearest faces of the tenant and keeps those of the group. Done when `top_k` are found, or when the pool already holds every
        face of the tenant. Otherwise the pool grows 4 times; past `pool_limit` it returns None and the caller runs the exact query.
        """
        pool = _SETTINGS.pool_start
        while pool <= _SETTINGS.pool_limit:
            raw = (await session.execute(POOL_SQL, {**params, "pool": pool})).all()
            rows = [r for r in raw if r[0] is not None]
            full = bool(raw) and len(raw[0]) > 3 and raw[0][3] >= pool
            if len(rows) >= params["top_k"] or not full:
                return rows
            pool *= 4
        return None

    async def nearest_other(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str, vector: tuple[float, ...]) -> Candidate | None:
        """
        @method DatabaseVectorSearchRepository.nearest_other
        @story US-API01-016
        The closest current template of any other active employee of the tenant (all groups; the same employee in the same group is left out, so a
        new photo of the same person is not a duplicate of the old one). The tenant comes from the scope. Uses the index.
        """
        await self._set_search_options(session, False)
        params = {"vector": vector_text(vector), "tenant_id": self._tenant(scope), "group_id": group_id, "external_user_id": external_user_id}
        row = (await session.execute(OTHER_SQL, params)).first()
        return None if row is None else Candidate(str(row[0]), str(row[1]), _unit(row[2]))

    async def group_size(self, session: Any, scope: TenantScope, group_id: str) -> int:
        """
        @method DatabaseVectorSearchRepository.group_size
        @story US-API02-004
        The number of current faces of active employees in the group, for this tenant only.
        """
        row = (await session.execute(SIZE_SQL, {"tenant_id": self._tenant(scope), "group_id": group_id})).first()
        return 0 if row is None else int(row[0])

    async def similarity_to_employee(self, session: Any, scope: TenantScope, group_id: str, external_user_id: str,
                                     vector: tuple[float, ...]) -> float | None:
        """
        @method DatabaseVectorSearchRepository.similarity_to_employee
        @story US-API02-004
        The similarity to the one current template of that active employee; None when the employee is not there (or is in another tenant).
        """
        params = {"vector": vector_text(vector), "tenant_id": self._tenant(scope), "group_id": group_id, "external_user_id": external_user_id}
        row = (await session.execute(ONE_SQL, params)).first()
        return None if row is None else _unit(row[0])

    async def _set_search_options(self, session: Any, exact: bool) -> None:
        """
        @method DatabaseVectorSearchRepository._set_search_options
        @story US-API02-004
        `hnsw.ef_search = 80` and strict-order iterative scan for the index; the index is switched off for an exact scan.
        """
        for statement in (EXACT_OPTIONS if exact else INDEX_OPTIONS):
            await session.execute(statement)

    @staticmethod
    def _tenant(scope: TenantScope) -> str:
        if scope.tenant_id is None:
            raise ValueError("a tenant scope is required")
        return scope.tenant_id


def _unit(value: Any) -> float:
    number = float(value)
    return 0.0 if number != number else min(1.0, max(0.0, number))
