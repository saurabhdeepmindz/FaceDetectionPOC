"""
@file     libs/recognition/errors/user_not_enrolled_exception.py
@module   Device API: recognition
@description
  Raised when a one-to-one check names an employee who is not enrolled in the tenant.
  In plain words: the reply is the same for an id that exists nowhere and an id that exists only in another tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/errors/user_not_enrolled_exception.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-02
@contract C-API02-01
"""

from libs.common import BaseApiException


class UserNotEnrolledException(BaseApiException):
    """
    @class UserNotEnrolledException
    @story US-API02-001
    @subtask ST-API02-001-BE-02
    @contract C-API02-01
    In plain words: reason code USER_NOT_ENROLLED. HTTP 422 (the suggested pick; Annex D D.2 also allows 404 - an open point). The
    hint and message never say whether the id exists elsewhere.
    @dependencies BaseApiException
    Class RTM: US-API02-001 | ST-API02-001-BE-02 | C-API02-01
    """

    code = "USER_NOT_ENROLLED"
    http_status = 422
    message = "This person is not enrolled."
