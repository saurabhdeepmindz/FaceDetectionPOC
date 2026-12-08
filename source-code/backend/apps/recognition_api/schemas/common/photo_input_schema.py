"""
@file     apps/recognition_api/schemas/common/photo_input_schema.py
@module   Device API: enrolment
@description
  The photos of a device call: `frames` (2 to 5 photos) or `image`, an optional `ir_image` and a `challenge_id`. Text that is not plain base64, such as a web address, is refused as INVALID_IMAGE and is never fetched.
  In plain words: one place that checks the pictures of every device call; the server has no code that opens an address.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/common/photo_input_schema.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-02
@contract C-API01-01
@owasp   A10 AC-SEC-API-01-06
"""

import re
from collections.abc import Mapping
from typing import Annotated, Any

from pydantic import StringConstraints, ValidationError, ValidationInfo, field_validator, model_validator

from apps.recognition_api.schemas.common.image_payload_schema import BASE64_FORM, MAX_BASE64_CHARS
from libs.common import InvalidRequestException, StrictRequestModel, ValidationErrorService
from libs.ml_runtime import InvalidImageException

MIN_FRAMES, MAX_FRAMES = 2, 5
CHALLENGE_FORM = re.compile(r"[A-Za-z0-9_-]{16,128}\Z", re.ASCII)
PICTURE_FIELDS = frozenset({"frames", "image", "ir_image"})
Picture = Annotated[str, StringConstraints(strict=True, max_length=MAX_BASE64_CHARS)]


class PhotoInput(StrictRequestModel):
    """
    @class PhotoInput
    @story US-API01-001
    @subtask ST-API01-001-BE-02
    @contract C-API01-01
    @owasp A10 AC-SEC-API-01-06
    In plain words: extend it in a request that takes photos. `frames` (2 to 5) wins over `image` when both are sent;
    a picture that is not plain base64 is INVALID_IMAGE (400); a count or type error names the field (400).
    @dependencies StrictRequestModel, InvalidImageException
    Class RTM: US-API01-001 | ST-API01-001-BE-02 | C-API01-01 | A10 AC-SEC-API-01-06
    """

    frames: list[Picture] | None = None
    image: Picture | None = None
    ir_image: Picture | None = None
    challenge_id: str | None = None

    @field_validator("*", mode="before")
    @classmethod
    def reject_control_characters(cls, value: Any, info: ValidationInfo) -> Any:
        """The base-class scan of every field, except the pictures: their characters are checked by the base64 pattern below."""
        if info.field_name not in PICTURE_FIELDS:
            cls._check(value)
        return value

    @field_validator("frames")
    @classmethod
    def check_frames(cls, value: list[str] | None) -> list[str] | None:
        """
        @method PhotoInput.check_photos
        @story US-API01-001
        2 to 5 pictures, each plain base64. A text that is not base64 (an address, a data URL) is INVALID_IMAGE; it is never opened.
        """
        if value is not None:
            if not MIN_FRAMES <= len(value) <= MAX_FRAMES:
                raise ValueError("frames must hold 2 to 5 photos")
            for item in value:
                _plain_base64(item)
        return value

    @field_validator("image", "ir_image")
    @classmethod
    def check_one_picture(cls, value: str | None) -> str | None:
        if value is not None:
            _plain_base64(value)
        return value

    @field_validator("challenge_id")
    @classmethod
    def check_challenge_id(cls, value: str | None) -> str | None:
        """
        @method PhotoInput.check_challenge_id
        @story US-API01-001
        16 to 128 characters of `A-Z a-z 0-9 _ -`.
        """
        if value is not None and CHALLENGE_FORM.match(value) is None:
            raise ValueError("challenge_id is not valid")
        return value

    @model_validator(mode="after")
    def need_a_photo(self) -> "PhotoInput":
        if self.frames is None and self.image is None:
            raise InvalidRequestException([("frames", "required")])
        return self

    def photos(self) -> list[str]:
        """The pictures to use: `frames` when sent, else the one `image`."""
        return list(self.frames) if self.frames is not None else [self.image or ""]

    @classmethod
    def from_body(cls, body: Mapping[str, Any]) -> "PhotoInput":
        """Builds the model from a decoded JSON body; a refusal is an InvalidRequestException (400, field names only)."""
        if not isinstance(body, Mapping):
            raise InvalidRequestException([("body", "not_an_object")])
        try:
            return cls.model_validate(dict(body))
        except ValidationError as error:
            raise InvalidRequestException(ValidationErrorService().issues(error.errors())) from None


def _plain_base64(text: str) -> None:
    if not text or BASE64_FORM.match(text) is None:
        raise InvalidImageException()
