"""
@file     libs/common/errors/conflict_exception.py
@module   Error handling
@description
  Refusal for a status change not allowed, or a repeated call with a different body (409).
  In plain words: reason code CONFLICT, status 409, fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-009, US-SEC01-010
@subtask  ST-SEC01-009-BE-04
@contract C-SEC01-01
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/conflict_exception.py
"""
from libs.common.errors.base_exception import BaseApiException


class ConflictException(BaseApiException):
    """
    @class ConflictException
    @story US-SEC01-009, US-SEC01-010
    @subtask ST-SEC01-009-BE-04
    @contract C-SEC01-01
    In plain words: reason code CONFLICT (409).
    @dependencies BaseApiException
    Class RTM: US-SEC01-009, US-SEC01-010 | ST-SEC01-009-BE-04 | C-SEC01-01
    """

    code = "CONFLICT"
    http_status = 409
    message = "The request conflicts with the current state."
