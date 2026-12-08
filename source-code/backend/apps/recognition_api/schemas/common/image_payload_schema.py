"""
@file     apps/recognition_api/schemas/common/image_payload_schema.py
@module   Input handling
@description
  Request part that carries a picture: `image_base64` (plain base64, length cap) and an optional `declared_name` (safe file name); extends StrictRequestModel.
  In plain words: every route that takes a picture uses this part; the picture is checked by content afterwards.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/schemas/common/image_payload_schema.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-01
"""
import base64
import binascii
import re
from typing import Any

from pydantic import Field, ValidationInfo, field_validator

from libs.common import StrictRequestModel

MAX_BYTES = 12 * 1024 * 1024
MAX_BASE64_CHARS = MAX_BYTES * 4 // 3
BASE64_FORM = re.compile(r"(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?\Z", re.ASCII)
NAME_FORM = re.compile(r"[A-Za-z0-9._-]{1,100}\Z", re.ASCII)


class ImagePayloadSchema(StrictRequestModel):
    """
    @class ImagePayloadSchema
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-01
    @dependencies StrictRequestModel
    Class RTM: US-SEC01-008 | ST-SEC01-008-BE-01 | no contract
    In plain words: a plain base64 picture text up to 12 MB of picture, and an optional safe file name.
    """

    image_base64: str = Field(max_length=MAX_BASE64_CHARS, strict=True)
    declared_name: str | None = None

    @field_validator("*", mode="before")
    @classmethod
    def reject_control_characters(cls, value: Any, info: ValidationInfo) -> Any:
        """
        @method ImagePayloadSchema.reject_control_characters
        @story US-SEC01-008
        The generic character scan of the base class, except for the picture text: a scan of 16 million characters
        one by one would cost seconds, and the pattern check below allows only base64 characters anyway.
        """
        if info.field_name != "image_base64":
            cls._check(value)
        return value

    @field_validator("image_base64")
    @classmethod
    def image_text_is_plain_base64(cls, value: str) -> str:
        """Only the base64 characters, in groups of four, with padding only at the end."""
        if not value or BASE64_FORM.match(value) is None:
            raise ValueError("image is not plain base64")
        return value

    @field_validator("declared_name")
    @classmethod
    def declared_name_is_a_safe_file_name(cls, value: str | None) -> str | None:
        """1 to 100 letters, digits, dot, dash and underscore; never only dots."""
        if value is None:
            return value
        if NAME_FORM.match(value) is None or set(value) == {"."}:
            raise ValueError("file name is not safe")
        return value

    def decode(self) -> bytes:
        """
        @method ImagePayloadSchema.decode
        @story US-SEC01-008
        The picture bytes. The text was checked, so this only fails on a damaged padding, as ValueError.
        """
        try:
            return base64.b64decode(self.image_base64, validate=True)
        except (binascii.Error, ValueError):
            raise ValueError("image is not valid base64") from None
