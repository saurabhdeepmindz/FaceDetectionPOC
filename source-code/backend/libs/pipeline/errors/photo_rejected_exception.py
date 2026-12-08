"""
@file     libs/pipeline/errors/photo_rejected_exception.py
@module   Device API: capture stage
@description
  A photo or live-person check that the capture stage refused: carries the reason code of Annex D.5, a message and a hint.
  In plain words: the caller gets a stable code and a sentence to show the person; no figures of the photo.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/errors/photo_rejected_exception.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-13
@contract C-API01-01
"""

from libs.common import BaseApiException


class PhotoRejectedException(BaseApiException):
    """
    @class PhotoRejectedException
    @story US-API01-002
    @subtask ST-API01-002-BE-13
    @contract C-API01-01
    In plain words: HTTP 422 with the reason code given (for example `TOO_BLURRY` or `SPOOF_DETECTED_PASSIVE_PAD`).
    @dependencies BaseApiException
    Class RTM: US-API01-002 | ST-API01-002-BE-13 | C-API01-01
    """

    http_status = 422

    def __init__(self, code: str, message: str, hint: str | None = None) -> None:
        super().__init__(hint)
        self.code = code
        self.message = message
