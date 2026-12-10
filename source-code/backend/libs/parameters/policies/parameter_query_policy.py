"""
@file     libs/parameters/policies/parameter_query_policy.py
@module   Tenant parameters
@description
  Checks the filters of the queue and the history.
  In plain words: dates are whole days (IST) inside 365 days, the page size is 1 to 200, the cursor and a request id are whole numbers, a state is one of the five; anything else is 400 and nothing is read.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-004, US-PLT05-008
@subtask  ST-PLT05-004-BE-02
@contract C-PLT05-04, C-PLT05-07
@owasp   A01 A03
"""
import re
import uuid
from datetime import date, datetime, time, timedelta, timezone
from typing import Any

from libs.common import InvalidRequestException
from libs.parameters.policies.parameter_catalogue_policy import BY_KEY
from libs.parameters.policies.parameter_view_policy import STATES

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
NUMBER = re.compile(r"\d{1,18}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS, DEFAULT_DAYS = 365, 30
DEFAULT_LIMIT, MAX_LIMIT = 50, 200


class ParameterQueryPolicy:
    """
    @class ParameterQueryPolicy
    @story US-PLT05-004, US-PLT05-008
    @subtask ST-PLT05-004-BE-02
    @contract C-PLT05-04, C-PLT05-07
    @owasp A01 A03
    In plain words: `queue` and `history` return the checked filters or raise 400 with every field that is wrong.
    @dependencies none
    Class RTM: US-PLT05-004 | ST-PLT05-004-BE-02 | C-PLT05-04 | A01 A03
    """

    @staticmethod
    def _paging(query: dict[str, Any], problems: list[tuple[str, str]]) -> tuple[int, int | None]:
        limit, before = DEFAULT_LIMIT, None
        raw = query.get("limit")
        if raw not in (None, ""):
            if isinstance(raw, str) and NUMBER.match(raw) and 1 <= int(raw) <= MAX_LIMIT:
                limit = int(raw)
            else:
                problems.append(("limit", "invalid"))
        raw = query.get("before")
        if raw not in (None, ""):
            if isinstance(raw, str) and NUMBER.match(raw):
                before = int(raw)
            else:
                problems.append(("before", "invalid"))
        return limit, before

    @staticmethod
    def _tenant(query: dict[str, Any], problems: list[tuple[str, str]]) -> uuid.UUID | None:
        raw = query.get("tenant")
        if raw in (None, ""):
            return None
        try:
            return uuid.UUID(str(raw))
        except ValueError:
            problems.append(("tenant", "invalid"))
            return None

    @classmethod
    def queue(cls, query: dict[str, Any]) -> tuple[str, uuid.UUID | None, int, int | None]:
        problems: list[tuple[str, str]] = []
        state = query.get("state") or "waiting"
        if state not in STATES:
            problems.append(("state", "invalid"))
        tenant = cls._tenant(query, problems)
        limit, before = cls._paging(query, problems)
        if problems:
            raise InvalidRequestException(problems)
        return str(state), tenant, limit, before

    @classmethod
    def history(cls, query: dict[str, Any], today: date, allow_tenant: bool) -> tuple[datetime, datetime, uuid.UUID | None, str | None, int, int | None]:
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=DEFAULT_DAYS - 1)), ("to", today)):
            value = query.get(name)
            if value in (None, ""):
                days[name] = fallback
            elif isinstance(value, str) and DAY_FORM.match(value):
                try:
                    days[name] = date.fromisoformat(value)
                except ValueError:
                    problems.append((name, "invalid"))
            else:
                problems.append((name, "invalid"))
        key = query.get("key")
        if key not in (None, "") and key not in BY_KEY:
            problems.append(("key", "invalid"))
        tenant = cls._tenant(query, problems) if allow_tenant else None
        limit, before = cls._paging(query, problems)
        if problems:
            raise InvalidRequestException(problems)
        first, last = days["from"], days["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > today or first < today - timedelta(days=KEPT_DAYS):
            raise InvalidRequestException([("to" if last > today else "from", "out_of_range")])
        return datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST), tenant, (key or None), limit, before
