"""
@file     libs/common/models/list_query_model.py
@module   Input handling
@description
  Base of every list query: only the sort and filter names the contract lists, a limit of 1 to 200 (default 50) that is refused when out of range, and an opaque cursor.
  In plain words: a list route cannot be asked to sort or filter by a name nobody listed; extend this class and list the names.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/list_query_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-02
@owasp   A03 AC-SEC-PLT-16
"""
import re
from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ValidationError, field_validator, model_validator

from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.models.strict_request_model import StrictRequestModel
from libs.common.services.request_limit_service import RequestLimitService
from libs.common.services.validation_error_service import ValidationErrorService

DEFAULT_LIMIT = 50
MAX_LIMIT = 200
CURSOR_FORM = re.compile(r"[A-Za-z0-9_-]{1,512}\Z", re.ASCII)
SORT_FORM = re.compile(r"-?[a-z][a-z0-9_]{0,62}\Z", re.ASCII)
LIMIT_FORM = re.compile(r"[0-9]{1,6}\Z", re.ASCII)
BASE_FIELDS = frozenset({"limit", "cursor", "sort"})


class ListQueryModel(StrictRequestModel):
    """
    @class ListQueryModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-02
    @owasp A03 AC-SEC-PLT-16
    In plain words: extend it, set `ALLOWED_SORT` and `ALLOWED_FILTERS`, and declare each filter as a field; anything
    else in the query is refused through the standard error.
    @dependencies StrictRequestModel, RequestLimitService.cap_page_size
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-02 | no contract | A03 AC-SEC-PLT-16
    """

    ALLOWED_SORT: ClassVar[frozenset[str]] = frozenset()
    ALLOWED_FILTERS: ClassVar[frozenset[str]] = frozenset()

    limit: int = DEFAULT_LIMIT
    cursor: str | None = None
    sort: str | None = None

    @field_validator("limit", mode="before")
    @classmethod
    def limit_is_a_plain_whole_number(cls, value: Any) -> Any:
        """A text limit must be digits only (no sign, space, exponent or other script); then the range is checked."""
        if isinstance(value, str):
            if LIMIT_FORM.match(value) is None:
                raise ValueError("limit must be a whole number")
            return int(value)
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("limit must be a whole number")
        return value

    @field_validator("limit")
    @classmethod
    def limit_is_in_range(cls, value: int) -> int:
        """Refused, not clipped, when outside 1 to 200."""
        if not 1 <= value <= MAX_LIMIT:
            raise ValueError("limit is out of range")
        return value

    @field_validator("cursor")
    @classmethod
    def cursor_is_opaque_and_plain(cls, value: str | None) -> str | None:
        if value is not None and CURSOR_FORM.match(value) is None:
            raise ValueError("cursor is not valid")
        return value

    @field_validator("sort")
    @classmethod
    def sort_is_on_the_list(cls, value: str | None) -> str | None:
        """Refuses a sort name that is not in `ALLOWED_SORT` (a leading minus means descending)."""
        if value is not None:
            name = value.removeprefix("-")
            if SORT_FORM.match(value) is None or name not in cls.ALLOWED_SORT:
                raise ValueError("sort is not on the list")
        return value

    @model_validator(mode="after")
    def check_sort_and_filters(self) -> "ListQueryModel":
        """
        @method ListQueryModel.check_sort_and_filters
        @story US-SEC01-005
        With `sort_is_on_the_list`: refuses a filter that was sent but is not in `ALLOWED_FILTERS`.
        """
        for field in self.model_fields_set - BASE_FIELDS:
            if field not in self.ALLOWED_FILTERS:
                raise ValueError(f"{field} is not a filter on the list")
        return self

    def effective_limit(self, limits: RequestLimitService) -> int:
        """
        @method ListQueryModel.effective_limit
        @story US-SEC01-011
        The page size a route reads: the asked limit held to the setting `max_page_size`.
        """
        return limits.cap_page_size(self.limit, DEFAULT_LIMIT)

    @classmethod
    def from_query(cls, params: Mapping[str, Any]) -> "ListQueryModel":
        """
        @method ListQueryModel.from_query
        @story US-SEC01-005
        Builds the model from query values and raises InvalidRequestException (400, field names only) on any refusal.
        A name given twice is refused, not merged.
        """
        for value in params.values():
            if isinstance(value, (list, tuple)):
                raise InvalidRequestException([("query", "repeated")])
        unlisted = [{"loc": (str(name),), "type": "not_listed"} for name in params
                    if name not in BASE_FIELDS and name not in cls.ALLOWED_FILTERS]
        if unlisted:
            raise InvalidRequestException(ValidationErrorService().issues(unlisted))
        try:
            return cls.model_validate(dict(params))
        except ValidationError as error:
            raise InvalidRequestException(ValidationErrorService().issues(error.errors())) from None
