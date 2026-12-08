"""
@file     libs/common/errors/unauthorized_exception.py
@module   Access control
@description
  reason codes UNAUTHORIZED (401) and FORBIDDEN (403).
  In plain words: reason codes UNAUTHORIZED (401) and FORBIDDEN (403).
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/unauthorized_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-06
@contract C-SEC01-01
"""

from __future__ import annotations

from libs.common.errors.base_exception import BaseApiException


class UnauthorizedException(BaseApiException):
    """
    @class UnauthorizedException
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-06
    @contract C-SEC01-01
    In plain words: a missing or wrong credential; code UNAUTHORIZED, status 401, one fixed message that names no reason.
    @dependencies BaseApiException
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-06 | C-SEC01-01
    """

    code = "UNAUTHORIZED"
    http_status = 401
    message = "Authentication is required."

    def __init__(self, reason: str | None = None) -> None:
        super().__init__()
        self.reason = reason  # for the security log only; never put in the response body
