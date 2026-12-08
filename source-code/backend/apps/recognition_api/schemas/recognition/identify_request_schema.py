"""
@file     apps/recognition_api/schemas/recognition/identify_request_schema.py
@module   Device API: recognition
@description
  The body of `POST /v1/faces/identify`: the group, the photos, an optional threshold and `top_k` (1 to 10).
  In plain words: every field has a type, length and range; the tenant never comes from the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/identify_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-010
@subtask  ST-API02-010-BE-02
@contract C-API02-02
@owasp   A03 AC-SEC-API-02-04
"""

import re
from dataclasses import dataclass
from typing import Annotated

from pydantic import Field, field_validator

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput

GROUP_FORM = re.compile(r"[A-Za-z0-9_-]{1,64}\Z", re.ASCII)
Threshold = Annotated[float, Field(strict=True, ge=0.0, le=1.0, allow_inf_nan=False)]
TopK = Annotated[int, Field(strict=True, ge=1, le=10)]


@dataclass(frozen=True)
class IdentifyCommand:
    """What the identify pipeline gets: the checked request plus the tenant and key from the guard."""

    tenant_id: str
    key_id: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    threshold: float | None
    top_k: int | None


class IdentifyRequest(PhotoInput):
    """
    @class IdentifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-02
    @contract C-API02-02
    @owasp A03 AC-SEC-API-02-04
    In plain words: `IdentifyRequest.from_body(body).to_command(tenant_id, key_id)`.
    @dependencies PhotoInput
    Class RTM: US-API02-010 | ST-API02-010-BE-02 | C-API02-02 | A03 AC-SEC-API-02-04
    """

    group_id: str = Field(min_length=1, max_length=64)
    threshold: Threshold | None = None
    top_k: TopK | None = None

    @field_validator("group_id", mode="before")
    @classmethod
    def group_is_text(cls, value: object) -> object:
        if not isinstance(value, str):
            raise ValueError("must be text")
        return value

    @field_validator("group_id")
    @classmethod
    def group_is_a_plain_id(cls, value: str) -> str:
        if GROUP_FORM.match(value) is None:
            raise ValueError("group_id is not valid")
        return value

    def to_command(self, tenant_id: str, key_id: str) -> IdentifyCommand:
        """
        @method IdentifyRequest.to_command
        @story US-API02-010
        """
        return IdentifyCommand(tenant_id=tenant_id, key_id=key_id, group_id=self.group_id, photos=tuple(self.photos()), ir_image=self.ir_image,
                               challenge_id=self.challenge_id, threshold=self.threshold, top_k=self.top_k)
