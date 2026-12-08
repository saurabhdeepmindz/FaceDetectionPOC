"""
@file     libs/recognition/repositories/vector_search/test_vector_search_repository.py
@module   Device API: recognition
@description
  Tests of the PostgreSQL vector search queries (statements and values; the database run is part of the release gate once the biometrics migration exists).
  In plain words: the tenant and group are in every query, values are bound, no vector comes back.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/repositories/vector_search/test_vector_search_repository.py
@lld-synced v0.1
@status   built
@story    US-API02-004
@subtask  ST-API02-004-BE-07
"""

import asyncio

import pytest

from libs.common import TenantScope
from libs.recognition import Candidate, DatabaseVectorSearchRepository
from libs.recognition.repositories.vector_search.database import vector_text

SCOPE = TenantScope.for_tenant("tenant-a", "k1")


class Result:
    def __init__(self, rows):
        self.rows = rows

    def all(self):
        return self.rows

    def first(self):
        return self.rows[0] if self.rows else None


class Session:
    def __init__(self, rows=()):
        self.rows, self.sent = list(rows), []

    async def execute(self, statement, params=None):
        self.sent.append((str(statement), params or {}))
        return Result(self.rows)


class TestVectorSearch:
    """
    @class TestVectorSearch
    @story US-API02-004
    @subtask ST-API02-004-BE-07
    In plain words: the tests of the vector search queries.
    """

    def test_nearest_filters_by_tenant_group_current_and_active(self):
        """
        @tc TC-API02-004-J01
        @story US-API02-004
        """
        session = Session([("e1", "E-1", 0.93, 10), ("e2", "E-2", 1.4, 10)])
        out = asyncio.run(DatabaseVectorSearchRepository().nearest(session, SCOPE, "g1", (0.1, 0.2), 3, exact=False))
        assert out == [Candidate("e1", "E-1", 0.93), Candidate("e2", "E-2", 1.0)]  # similarity clamped
        sql, params = session.sent[-1]
        assert "t.tenant_id = :tenant_id" in sql and "e.group_id = :group_id" in sql and "t.is_current" in sql and "e.is_active" in sql
        assert "MATERIALIZED" in sql and "LIMIT :pool" in sql  # the index search reads the nearest faces of the tenant first
        assert params["tenant_id"] == "tenant-a" and params["group_id"] == "g1" and params["top_k"] == 3
        assert "0.1" not in sql and "g1" not in sql  # values are bound, never written into the text

    def test_search_options_per_mode(self):
        """
        @tc TC-API02-004-P01
        @story US-API02-004
        """
        index, exact = Session(), Session()
        asyncio.run(DatabaseVectorSearchRepository().nearest(index, SCOPE, "g", (0.1,), 1, exact=False))
        asyncio.run(DatabaseVectorSearchRepository().nearest(exact, SCOPE, "g", (0.1,), 1, exact=True))
        assert "hnsw.ef_search = 80" in index.sent[0][0] and "strict_order" in index.sent[1][0]
        assert "enable_indexscan = off" in exact.sent[0][0]

    def test_pool_grows_then_falls_back_to_the_exact_query(self):
        """
        @tc TC-API02-004-P02
        @story US-API02-004
        """
        class Pool(Session):
            """Every pool is full of other groups' faces (one row with no person, pool size = pool); the exact query answers at last."""

            async def execute(self, statement, params=None):
                self.sent.append((str(statement), params or {}))
                if "pool" in (params or {}):
                    return Result([(None, None, None, params["pool"])])
                return Result([("e9", "E-9", 0.7)])

        session = Pool()
        out = asyncio.run(DatabaseVectorSearchRepository().nearest(session, SCOPE, "g", (0.1,), 3, exact=False))
        pools = [p["pool"] for _sql, p in session.sent if "pool" in p]
        assert pools == [50, 200, 800, 3200, 12800] and out == [Candidate("e9", "E-9", 0.7)]
        assert "MATERIALIZED" not in session.sent[-1][0]  # the last statement is the exact query

        class Short(Session):
            """The pool already holds every face of the tenant (size under the pool): the answer stands, nothing more is read."""

            async def execute(self, statement, params=None):
                self.sent.append((str(statement), params or {}))
                return Result([("e1", "E-1", 0.9, 20)])

        short = Short()
        assert asyncio.run(DatabaseVectorSearchRepository().nearest(short, SCOPE, "g", (0.1,), 3, exact=False)) == [Candidate("e1", "E-1", 0.9)]
        assert len([1 for _s, p in short.sent if "pool" in p]) == 1

    def test_top_k_is_held_to_1_to_10(self):
        """
        @tc -
        @story US-API02-004
        """
        for asked, held in ((0, 1), (-5, 1), (50, 10), (3, 3)):
            session = Session()
            asyncio.run(DatabaseVectorSearchRepository().nearest(session, SCOPE, "g", (0.1,), asked, exact=True))
            assert session.sent[-1][1]["top_k"] == held

    def test_similarity_to_employee_is_none_when_absent(self):
        """
        @tc TC-API02-004-J02
        @story US-API02-004
        """
        repo = DatabaseVectorSearchRepository()
        assert asyncio.run(repo.similarity_to_employee(Session(), SCOPE, "g", "E-1", (0.1,))) is None
        session = Session([(0.8,)])
        assert asyncio.run(repo.similarity_to_employee(session, SCOPE, "g", "E-1", (0.1,))) == 0.8
        assert "e.external_user_id = :external_user_id" in session.sent[0][0] and "e.is_active" in session.sent[0][0]

    def test_platform_scope_is_refused(self):
        """
        @tc -
        @story US-API02-004
        """
        with pytest.raises(ValueError, match="tenant"):
            asyncio.run(DatabaseVectorSearchRepository().nearest(Session(), TenantScope.platform_wide("a"), "g", (0.1,), 1, exact=True))

    def test_vector_text_refuses_bad_numbers(self):
        """
        @tc -
        @story US-API02-004
        """
        assert vector_text((0.5, 1)) == "[0.5,1.0]"
        for bad in ((), (float("nan"),), (float("inf"),), (True,), ("x",), ("1); DROP TABLE x;--",)):
            with pytest.raises(ValueError, match="finite"):
                vector_text(bad)
