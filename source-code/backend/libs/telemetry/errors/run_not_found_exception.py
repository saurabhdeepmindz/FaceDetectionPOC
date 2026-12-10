"""
@file     libs/telemetry/errors/run_not_found_exception.py
@module   Accuracy and speed dashboard
@description
  Refusal for an evaluation run that is not the tenant's (or does not exist).
  In plain words: 404 RUN_NOT_FOUND with one fixed message; another tenant's run looks exactly like a missing one.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-003
@subtask  ST-TEN10-003-BE-04
@contract C-TEN10-02
"""
from libs.common import BaseApiException


class RunNotFoundException(BaseApiException):
    """
    @class RunNotFoundException
    @story US-TEN10-003
    @subtask ST-TEN10-003-BE-04
    @contract C-TEN10-02
    In plain words: 404 RUN_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-04 | C-TEN10-02
    """

    code = "RUN_NOT_FOUND"
    http_status = 404
    message = "That evaluation run was not found."
