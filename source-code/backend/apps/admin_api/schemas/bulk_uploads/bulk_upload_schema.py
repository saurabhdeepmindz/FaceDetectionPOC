"""
@file     apps/admin_api/schemas/bulk_uploads/bulk_upload_schema.py
@module   Admin API
@description
  The body of the bulk upload start: the CSV list as text and the photos with their file names.
  In plain words: a field not listed is refused; the list may have line breaks (nothing else may be a control character); the service checks every row and photo again.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-05
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import unicodedata
from typing import Any

from pydantic import Field, StrictStr, ValidationInfo, field_validator

from libs.common import StrictRequestModel

LIST_MAX = 400_000
PHOTO_MAX = 12 * 1024 * 1024 * 4 // 3 + 4
ALLOWED_BREAKS = {"\n", "\r", "\t"}


class PhotoItemSchema(StrictRequestModel):
    """One photo: its file name (the employee ID and .jpg or .png) and plain base64."""

    name: StrictStr = Field(min_length=1, max_length=100)
    image: StrictStr = Field(min_length=1, max_length=PHOTO_MAX)


class BulkUploadSchema(StrictRequestModel):
    """
    @class BulkUploadSchema
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-05
    In plain words: `list_csv` (header employee_id,name,group) and `photos`. The tenant is never in the body.
    """

    list_csv: StrictStr = Field(min_length=1, max_length=LIST_MAX)
    photos: list[PhotoItemSchema] = Field(max_length=501)

    @field_validator("*", mode="before")
    @classmethod
    def reject_control_characters(cls, value: Any, info: ValidationInfo) -> Any:
        """The base-class scan of every field, except the list: its line breaks are checked by `list_may_have_lines` below."""
        if info.field_name != "list_csv":
            cls._check(value)
        return value

    @field_validator("list_csv", mode="before")
    @classmethod
    def list_may_have_lines(cls, value: Any) -> Any:
        """The list is several lines, so line feed, carriage return and tab are allowed here; any other control or format character is not."""
        if isinstance(value, str) and any(unicodedata.category(c) in {"Cc", "Cf", "Zl", "Zp"} and c not in ALLOWED_BREAKS for c in value.removeprefix("﻿")):
            raise ValueError("control characters are not allowed")
        return value
