"""
@file     apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py
@module   Device API: presence gate
@description
  The body of the inspect-frame call.
  In plain words: one picture and the mode (verify or enroll); a web address is INVALID_IMAGE; unknown fields, including a tenant or group, are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-03
@contract C-API04-05
"""

import base64
import binascii
from collections.abc import Mapping
from typing import Any

from pydantic import ValidationError, field_validator

from apps.recognition_api.schemas.common.photo_input_schema import Picture, _plain_base64
from libs.common import InvalidRequestException, StrictRequestModel, ValidationErrorService
from libs.ml_runtime import InvalidImageException

MODES = ("verify", "enroll")


class InspectFrameRequest(StrictRequestModel):
    """
    @class InspectFrameRequest
    @story US-API04-005
    @subtask ST-API04-005-BE-03
    @contract C-API04-05
    @owasp A03 AC-SEC-API-04-05
    In plain words: `InspectFrameRequest.from_body(body)`; `image_bytes()` gives the decoded bytes. The type of the picture is read later from its content.
    @dependencies StrictRequestModel
    Class RTM: US-API04-005 | ST-API04-005-BE-03 | C-API04-05 | A03 AC-SEC-API-04-05
    """

    image: Picture
    mode: str

    @field_validator("image")
    @classmethod
    def check_image(cls, value: str) -> str:
        """
        @method InspectFrameRequest.check_image
        @story US-API04-005
        @owasp A03 AC-SEC-API-04-05
        Plain base64 only: an address or a data URL is INVALID_IMAGE and is never opened.
        """
        _plain_base64(value)
        return value

    @field_validator("mode")
    @classmethod
    def check_mode(cls, value: str) -> str:
        """
        @method InspectFrameRequest.check_mode
        @story US-API04-005
        Exactly `verify` or `enroll`.
        """
        if value not in MODES:
            raise ValueError("mode must be verify or enroll")
        return value

    def image_bytes(self) -> bytes:
        """
        @method InspectFrameRequest.image_bytes
        @story US-API04-005
        """
        try:
            return base64.b64decode(self.image, validate=True)
        except (binascii.Error, ValueError):
            raise InvalidImageException() from None

    @classmethod
    def from_body(cls, body: Mapping[str, Any]) -> "InspectFrameRequest":
        """
        @method InspectFrameRequest.from_body
        @story US-API04-005
        A refusal is an InvalidRequestException (400, field names only) or INVALID_IMAGE.
        """
        if not isinstance(body, Mapping):
            raise InvalidRequestException([("body", "not_an_object")])
        try:
            return cls.model_validate(dict(body))
        except ValidationError as error:
            raise InvalidRequestException(ValidationErrorService().issues(error.errors())) from None
