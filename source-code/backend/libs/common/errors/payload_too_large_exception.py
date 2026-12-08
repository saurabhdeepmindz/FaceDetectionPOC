"""
@file     libs/common/errors/payload_too_large_exception.py
@module   Input handling
@description
  Refusal for a request or file above its size cap: reason code PAYLOAD_TOO_LARGE (413).
  In plain words: reason code PAYLOAD_TOO_LARGE, status 413, fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/payload_too_large_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008, US-SEC01-011
@subtask  ST-SEC01-008-BE-03
@contract C-SEC01-01
"""
from libs.common.errors.base_exception import BaseApiException


class PayloadTooLargeException(BaseApiException):
    """
    @class PayloadTooLargeException
    @story US-SEC01-008, US-SEC01-011
    @subtask ST-SEC01-008-BE-03
    @contract C-SEC01-01
    In plain words: reason code PAYLOAD_TOO_LARGE (413).
    @dependencies BaseApiException
    Class RTM: US-SEC01-008, US-SEC01-011 | ST-SEC01-008-BE-03 | C-SEC01-01
    """

    code = "PAYLOAD_TOO_LARGE"
    http_status = 413
    message = "The request is too large."
