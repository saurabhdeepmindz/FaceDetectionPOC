"""
@file     libs/liveness/errors/invalid_challenge_exception.py
@module   Device API: live person
@description
  A challenge that is unknown, expired, already used or another tenant's.
  In plain words: HTTP 422 with INVALID_OR_REPLAYED_CHALLENGE; one text for all four cases, so a caller learns nothing about which.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/errors/invalid_challenge_exception.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-01
@contract C-API03-02
"""

from libs.common import BaseApiException


class InvalidChallengeException(BaseApiException):
    """
    @class InvalidChallengeException
    @story US-API03-006
    @subtask ST-API03-006-BE-01
    @contract C-API03-02
    In plain words: HTTP 422, code INVALID_OR_REPLAYED_CHALLENGE, a fixed message and hint.
    @dependencies BaseApiException
    Class RTM: US-API03-006 | ST-API03-006-BE-01 | C-API03-02
    """

    code = "INVALID_OR_REPLAYED_CHALLENGE"
    http_status = 422
    message = "The challenge is unknown, expired or already used."

    def __init__(self) -> None:
        super().__init__("Start again.")
