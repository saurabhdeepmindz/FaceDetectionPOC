"""
@file     libs/database/services/safe_query_service.py
@module   Input handling
@description
  Escapes search text for a LIKE query and builds the ORDER BY from an allowed map, never from the text a caller sent.
  In plain words: search text is data (the % and _ in it are letters, not wildcards); a sort name picks a column from a fixed list or is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/safe_query_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-01
@owasp   A03 AC-SEC-PLT-13
"""

from collections.abc import Mapping
from typing import Any

from sqlalchemy import Select

from libs.common import InvalidRequestException

LIKE_ESCAPE = "\\"
MAX_SEARCH_CHARS = 200


class SafeQueryService:
    """
    @class SafeQueryService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-01
    @owasp A03 AC-SEC-PLT-13
    In plain words: `like_pattern` makes a "contains" pattern in which the user's own `%`, `_` and `\\` are plain
    letters (use it with `column.like(pattern, escape=LIKE_ESCAPE)`); `order_by` adds a sort whose column is taken from
    the allowed map and never from text.
    @dependencies none
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-01 | no contract | A03 AC-SEC-PLT-13
    """

    def like_pattern(self, text: str) -> str:
        """
        @method SafeQueryService.like_pattern
        @story US-SEC01-006
        Escapes the escape character first, then `%` and `_`; wraps the result in `%...%`. Text that is not a string or is
        longer than 200 characters is refused (400).
        """
        if not isinstance(text, str) or len(text) > MAX_SEARCH_CHARS:
            raise InvalidRequestException([("search", "invalid")])
        escaped = text.replace(LIKE_ESCAPE, LIKE_ESCAPE * 2).replace("%", LIKE_ESCAPE + "%").replace("_", LIKE_ESCAPE + "_")
        return f"%{escaped}%"

    def order_by(self, statement: Select, model: Any, sort: str | None, allowed: Mapping[str, str]) -> Select:
        """
        @method SafeQueryService.order_by
        @story US-SEC01-006
        `sort` is a name from `allowed` with an optional leading `-` for descending; `allowed` maps the name to the
        attribute of `model`. No sort gives the statement back unchanged. A name that is not in `allowed` is refused (400):
        the text is looked up, never used as a column.
        """
        if sort is None:
            return statement
        if not isinstance(sort, str):
            raise InvalidRequestException([("sort", "invalid")])
        name = sort.removeprefix("-")
        if name not in allowed:
            raise InvalidRequestException([("sort", "not_listed")])
        column = getattr(model, allowed[name])
        return statement.order_by(column.desc() if sort.startswith("-") else column.asc())
