"""
@file     libs/ml_runtime/errors/invalid_image_exception.py
@module   Input handling
@description
  Refusal for an image that cannot be decoded or has the wrong type: reason code INVALID_IMAGE (400,
  existing code of Annex D.5).
  In plain words: reason code INVALID_IMAGE, status 400, fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/ml_runtime/errors/invalid_image_exception.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008, US-SEC01-011
@subtask  ST-SEC01-008-BE-03
@contract C-SEC01-01
"""
from libs.common import BaseApiException


class InvalidImageException(BaseApiException):
    """
    @class InvalidImageException
    @story US-SEC01-008, US-SEC01-011
    @subtask ST-SEC01-008-BE-03
    @contract C-SEC01-01
    In plain words: reason code INVALID_IMAGE (400).
    @dependencies BaseApiException
    Class RTM: US-SEC01-008, US-SEC01-011 | ST-SEC01-008-BE-03 | C-SEC01-01
    """

    code = "INVALID_IMAGE"
    http_status = 400
    message = "The image could not be read."
