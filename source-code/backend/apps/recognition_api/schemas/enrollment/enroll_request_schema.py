"""
@file     apps/recognition_api/schemas/enrollment/enroll_request_schema.py
@module   Device API: enrolment
@description
  The body of `POST /v1/faces/enroll`: who is enrolled (employee id, name, group), the photos, optional details (metadata) and the option to require the live-person check.
  In plain words: every field has a type, length and range; hostile text stays plain text; a field that is not listed is refused; the tenant never comes from the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/enrollment/enroll_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-03
@contract C-API01-01
@owasp   A03 AC-SEC-API-01-04
"""

import json
import math
import re
from dataclasses import dataclass
from typing import Any

from pydantic import Field, field_validator

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput

EMPLOYEE_FORM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:@-]{0,63}\Z", re.ASCII)
GROUP_FORM = re.compile(r"[A-Za-z0-9_-]{1,64}\Z", re.ASCII)  # DR-08: the group id is the site id as text
KEY_FORM = re.compile(r"[A-Za-z0-9_.-]{1,40}\Z", re.ASCII)
MAX_KEYS, MAX_VALUE_CHARS, MAX_METADATA_BYTES = 20, 200, 4000


@dataclass(frozen=True)
class EnrollCommand:
    """What the pipeline gets: the validated request plus the tenant and key taken from the key (never from the body)."""

    tenant_id: str
    key_id: str
    external_user_id: str
    full_name: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    metadata: dict
    require_liveness: bool | None


class EnrollRequest(PhotoInput):
    """
    @class EnrollRequest
    @story US-API01-001
    @subtask ST-API01-001-BE-03
    @contract C-API01-01
    @owasp A03 AC-SEC-API-01-04
    In plain words: `EnrollRequest.from_body(body)` returns the checked request or raises 400 naming the field;
    `to_command(tenant_id, key_id)` builds the command for the pipeline.
    @dependencies PhotoInput
    Class RTM: US-API01-001 | ST-API01-001-BE-03 | C-API01-01 | A03 AC-SEC-API-01-04
    """

    external_user_id: str = Field(min_length=1, max_length=64)
    full_name: str = Field(min_length=1, max_length=200)
    group_id: str = Field(min_length=1, max_length=64)
    metadata: dict[str, Any] | None = None
    require_liveness: bool | None = Field(default=None, strict=True)

    @field_validator("external_user_id", "full_name", "group_id", mode="before")
    @classmethod
    def text_is_text(cls, value: Any) -> Any:
        if not isinstance(value, str):
            raise ValueError("must be text")
        return value

    @field_validator("external_user_id")
    @classmethod
    def check_text_fields(cls, value: str) -> str:
        """
        @method EnrollRequest.check_text_fields
        @story US-API01-001
        Employee id: 1 to 64 plain characters starting with a letter or digit (`A-Z a-z 0-9 . _ : @ -`).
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

    @field_validator("metadata")
    @classmethod
    def check_metadata(cls, value: dict | None) -> dict | None:
        """
        @method EnrollRequest.check_metadata
        @story US-API01-001
        A flat object: at most 20 keys of `A-Z a-z 0-9 . _ -`; each value is text up to 200 characters, a whole number, a finite
        number or true/false; at most 4000 bytes in all. Nothing nested, nothing evaluated.
        """
        if value is None:
            return None
        if len(value) > MAX_KEYS:
            raise ValueError("metadata has too many keys")
        for key, item in value.items():
            if not isinstance(key, str) or KEY_FORM.match(key) is None or not _plain_value(item):
                raise ValueError("metadata is not valid")
        if len(json.dumps(value, ensure_ascii=False).encode("utf-8")) > MAX_METADATA_BYTES:
            raise ValueError("metadata is too large")
        return value

    def to_command(self, tenant_id: str, key_id: str) -> EnrollCommand:
        """
        @method EnrollRequest.to_command
        @story US-API01-001
        The tenant and the key come from the guard, never from the body (the body cannot carry them: unknown fields are refused).
        """
        return EnrollCommand(tenant_id=tenant_id, key_id=key_id, external_user_id=self.external_user_id, full_name=self.full_name,
                             group_id=self.group_id, photos=tuple(self.photos()), ir_image=self.ir_image, challenge_id=self.challenge_id,
                             metadata=dict(self.metadata or {}), require_liveness=self.require_liveness)


def _plain_value(item: Any) -> bool:
    if isinstance(item, bool):
        return True
    if isinstance(item, str):
        return len(item) <= MAX_VALUE_CHARS
    if isinstance(item, int):
        return abs(item) <= 2**53
    return isinstance(item, float) and math.isfinite(item)
