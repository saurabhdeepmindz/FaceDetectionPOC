"""
@file     libs/common/services/validation_error_service.py
@module   Input handling
@description
  Turns the errors of a request check into a list of field name plus rule name; the value that was sent is never in it.
  In plain words: the caller is told which field broke which rule, never what it sent.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/validation_error_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-04
@contract C-SEC01-01
@owasp   A03 AC-SEC-PLT-12
"""
import re
from collections.abc import Iterable
from typing import Any

from libs.common.errors.invalid_request_exception import InvalidRequestException

SOURCES = frozenset({"body", "query", "path", "header", "cookie"})
UNSAFE = re.compile(r"[^A-Za-z0-9_.\[\]-]")
MAX_NAME = 64
MAX_ISSUES = 50


class ValidationErrorService:
    """
    @class ValidationErrorService
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-04
    @contract C-SEC01-01
    @owasp A03 AC-SEC-PLT-12
    In plain words: names the field and the rule, never echoes the value. A field name that comes from the sender
    (an unknown key) is cut to safe characters and 64 characters, so it cannot carry a line break or markup.
    @dependencies InvalidRequestException
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-04 | C-SEC01-01 | A03 AC-SEC-PLT-12
    """

    def issues(self, errors: Iterable[Any]) -> list[tuple[str, str]]:
        """
        @method ValidationErrorService.issues
        @story US-SEC01-005
        One `(field, rule)` pair for each error, without repeats, at most 50. Only the location and the error
        type are read; the message, the input and the context of an error are never touched.
        """
        found: list[tuple[str, str]] = []
        for error in errors:
            pair = self._pair(error)
            if pair not in found:
                found.append(pair)
            if len(found) >= MAX_ISSUES:
                break
        return found

    def to_field_issues(self, errors: Iterable[Any]) -> None:
        """
        @method ValidationErrorService.to_field_issues
        @story US-SEC01-005
        Raises `InvalidRequestException` (400, INVALID_REQUEST) with the issues. No service has run at this point,
        so nothing is saved.
        """
        raise InvalidRequestException(self.issues(errors))

    def _pair(self, error: Any) -> tuple[str, str]:
        loc = error.get("loc", ()) if isinstance(error, dict) else ()
        loc = tuple(loc) if isinstance(loc, (tuple, list)) else ()
        if loc and loc[0] in SOURCES:
            loc = loc[1:]
        name = ""
        for part in loc:
            if isinstance(part, int) and not isinstance(part, bool):
                name += f"[{part}]"
            else:
                name += ("." if name else "") + self._clean(str(part))
        kind = error.get("type", "invalid") if isinstance(error, dict) else "invalid"
        return (name[:MAX_NAME] or "request", self._clean(str(kind)) or "invalid")

    @staticmethod
    def _clean(text: str) -> str:
        return UNSAFE.sub("", text)[:MAX_NAME]
