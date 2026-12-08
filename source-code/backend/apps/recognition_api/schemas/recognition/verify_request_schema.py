"""
@file     apps/recognition_api/schemas/recognition/verify_request_schema.py
@module   Device API: recognition
@description
  The body of `POST /v1/faces/verify`: the employee, the group, the photos and an optional threshold. (Pulled forward from S31 so the route can be built.)
  In plain words: every field has a type, length and range; the tenant never comes from the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/verify_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-010
@subtask  ST-API02-010-BE-01
@contract C-API02-01
@owasp   A03 AC-SEC-API-02-04
"""

import re
from dataclasses import dataclass
from typing import Annotated

from pydantic import Field, field_validator

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput

EMPLOYEE_FORM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:@-]{0,63}\Z", re.ASCII)
GROUP_FORM = re.compile(r"[A-Za-z0-9_-]{1,64}\Z", re.ASCII)
Threshold = Annotated[float, Field(strict=True, ge=0.0, le=1.0, allow_inf_nan=False)]


@dataclass(frozen=True)
class VerifyCommand:
    """What the verify pipeline gets: the checked request plus the tenant and key from the guard."""

    tenant_id: str
    key_id: str
    external_user_id: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    threshold: float | None


class VerifyRequest(PhotoInput):
    """
    @class VerifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-01
    @contract C-API02-01
    @owasp A03 AC-SEC-API-02-04
    In plain words: `VerifyRequest.from_body(body).to_command(tenant_id, key_id)`.
    @dependencies PhotoInput
    Class RTM: US-API02-010 | ST-API02-010-BE-01 | C-API02-01 | A03 AC-SEC-API-02-04
    """

    external_user_id: str = Field(min_length=1, max_length=64)
    group_id: str = Field(min_length=1, max_length=64)
    threshold: Threshold | None = None

    @field_validator("external_user_id", "group_id", mode="before")
    @classmethod
    def text_is_text(cls, value: object) -> object:
        if not isinstance(value, str):
            raise ValueError("must be text")
        return value

    @field_validator("external_user_id")
    @classmethod
    def check_fields(cls, value: str) -> str:
        """
        @method VerifyRequest.check_fields
        @story US-API02-010
        Employee id: 1 to 64 plain characters starting with a letter or digit.
        """
        if EMPLOYEE_FORM.match(value) is None:
            raise ValueError("external_user_id is not valid")
        return value

    @field_validator("group_id")
    @classmethod
    def group_is_a_plain_id(cls, value: str) -> str:
        if GROUP_FORM.match(value) is None:
            raise ValueError("group_id is not valid")
        return value

    def to_command(self, tenant_id: str, key_id: str) -> VerifyCommand:
        """
        @method VerifyRequest.to_command
        @story US-API02-010
        """
        return VerifyCommand(tenant_id=tenant_id, key_id=key_id, external_user_id=self.external_user_id, group_id=self.group_id,
                             photos=tuple(self.photos()), ir_image=self.ir_image, challenge_id=self.challenge_id, threshold=self.threshold)
