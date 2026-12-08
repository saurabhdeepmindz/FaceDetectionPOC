"""
@file     libs/common/errors/service_unavailable_exception.py
@module   Error handling
@description
  SERVICE_UNAVAILABLE (503): an outside system or a check could not answer.
  In plain words: the one refusal used when a call outside the server fails or a check cannot decide;
  it never carries the inner message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/service_unavailable_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-02
@contract C-SEC01-01
"""
from libs.common.errors.base_exception import BaseApiException


class ServiceUnavailableException(BaseApiException):
    """
    @class ServiceUnavailableException
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-02
    @contract C-SEC01-01
    In plain words: reason code SERVICE_UNAVAILABLE, status 503, fixed message.
    @dependencies BaseApiException
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-02 | C-SEC01-01
    """

    code = "SERVICE_UNAVAILABLE"
    http_status = 503
    message = "The service is temporarily unavailable. Try again later."
