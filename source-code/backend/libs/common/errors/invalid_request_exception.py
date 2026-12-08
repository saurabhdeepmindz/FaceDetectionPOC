"""
@file     libs/common/errors/invalid_request_exception.py
@module   Input handling
@description
  Refusal for a request that fails its schema: reason code INVALID_REQUEST (400); carries the field
  issues (field name and rule name, never the submitted value).
  In plain words: a bad request is refused with a fixed code and the list of fields that were wrong.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/invalid_request_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-05
@contract C-SEC01-01
"""
from collections.abc import Iterable

from libs.common.errors.base_exception import BaseApiException


class InvalidRequestException(BaseApiException):
    """
    @class InvalidRequestException
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-05
    @contract C-SEC01-01
    In plain words: reason code INVALID_REQUEST (400), carries the field issues.
    @dependencies BaseApiException
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-05 | C-SEC01-01
    """

    code = "INVALID_REQUEST"
    http_status = 400
    message = "The request is not valid."

    def __init__(self, issues: Iterable[tuple[str, str]] = (), hint: str | None = None) -> None:
        """
        @method InvalidRequestException.__init__
        @story US-SEC01-005
        Keeps the issues as a list of `{"field": name, "rule": rule}`; a value is never stored.
        """
        super().__init__(hint)
        self.issues: list[dict[str, str]] = [{"field": str(f), "rule": str(r)} for f, r in issues]
