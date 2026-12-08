"""
@file     libs/database/services/test_safe_query_service.py
@module   Input handling
@description
  Tests of SafeQueryService: LIKE text is escaped and the sort column comes only from the allowed map.
  In plain words: hostile search and sort text stays data.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/test_safe_query_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-01
"""

import pytest
from sqlalchemy import String, select
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from libs.common import InvalidRequestException
from libs.database.services.safe_query_service import LIKE_ESCAPE, SafeQueryService


class _Base(DeclarativeBase):
    pass


class _Thing(_Base):
    __tablename__ = "things"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    created_at: Mapped[str] = mapped_column(String)


ALLOWED = {"name": "name", "created": "created_at"}
SERVICE = SafeQueryService()


def _sql(statement) -> str:
    return str(statement.compile(dialect=postgresql.dialect())).lower()


class TestSafeQueryService:
    """
    @class TestSafeQueryService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-01
    In plain words: the unit tests of the LIKE escape and the sort map.
    """

    def test_tc_sec01_006_s01(self):
        """
        @tc TC-SEC01-006-S01
        @story US-SEC01-006
        In plain words: % and _ in the search text are letters; the pattern is a bound value, the sort is a fixed column.
        """
        assert SERVICE.like_pattern("50%_off") == "%50\\%\\_off%"
        statement = select(_Thing).where(_Thing.name.like(SERVICE.like_pattern("a%b"), escape=LIKE_ESCAPE))
        sql = _sql(SERVICE.order_by(statement, _Thing, "-created", ALLOWED))
        assert "like %(name_1)s::varchar escape" in sql and "a%b" not in sql and sql.rstrip().endswith("things.created_at desc")

    def test_the_escape_character_is_escaped_first(self):
        assert SERVICE.like_pattern("a\\b") == "%a\\\\b%"
        assert SERVICE.like_pattern("\\%") == "%\\\\\\%%"
        assert SERVICE.like_pattern("") == "%%"

    def test_plain_text_and_hostile_quotes_are_left_as_text(self):
        for text in ("asha", "O'Brien", "'; DROP TABLE things; --", "caf\u00e9"):
            assert SERVICE.like_pattern(text) == f"%{text}%"

    def test_non_text_or_over_long_search_is_refused(self):
        for bad in (None, 5, b"x", ["a"], "x" * 201):
            with pytest.raises(InvalidRequestException):
                SERVICE.like_pattern(bad)
        assert SERVICE.like_pattern("x" * 200).endswith("%")

    def test_the_sort_name_picks_a_listed_column(self):
        base = select(_Thing)
        assert _sql(SERVICE.order_by(base, _Thing, "name", ALLOWED)).endswith("things.name asc")
        assert _sql(SERVICE.order_by(base, _Thing, "-name", ALLOWED)).endswith("things.name desc")
        assert _sql(SERVICE.order_by(base, _Thing, None, ALLOWED)) == _sql(base)

    def test_a_name_that_is_not_listed_is_refused_and_never_reaches_sql(self):
        for hostile in ("password_hash", "id", "name; drop table things", "name,id", "(select 1)", "", "-", "--name", "NAME", "created_at"):
            with pytest.raises(InvalidRequestException) as caught:
                SERVICE.order_by(select(_Thing), _Thing, hostile, ALLOWED)
            assert caught.value.http_status == 400
        with pytest.raises(InvalidRequestException):
            SERVICE.order_by(select(_Thing), _Thing, 5, ALLOWED)

    def test_the_input_statement_is_not_changed(self):
        base = select(_Thing)
        SERVICE.order_by(base, _Thing, "name", ALLOWED)
        assert "order by" not in _sql(base)
