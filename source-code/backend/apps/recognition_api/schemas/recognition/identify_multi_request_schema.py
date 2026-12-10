"""
@file     apps/recognition_api/schemas/recognition/identify_multi_request_schema.py
@module   Device API: recognition
@description
  The checked body of POST /v1/faces/identify-multi: one photo and the group, and optionally a stricter threshold.
  In plain words: one `image` of several people and the `group_id` to look in; a burst, an infrared image, a challenge id or a candidate count are not used here and are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-03
@contract C-API02-04
@owasp   A03 AC-SEC-API-02-04
"""
from pydantic import Field, field_validator, model_validator

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput
from apps.recognition_api.schemas.recognition.identify_request_schema import GROUP_FORM, Threshold
from libs.common import InvalidRequestException
from libs.pipeline import MultiCommand


class IdentifyMultiRequest(PhotoInput):
    """
    @class IdentifyMultiRequest
    @story US-API02-019
    @subtask ST-API02-019-BE-03
    @contract C-API02-04
    @owasp A03 AC-SEC-API-02-04
    In plain words: `IdentifyMultiRequest.from_body(body).to_command(tenant_id, key_id)`.
    @dependencies PhotoInput
    Class RTM: US-API02-019 | ST-API02-019-BE-03 | C-API02-04 | A03 AC-SEC-API-02-04
    """

    group_id: str = Field(min_length=1, max_length=64)
    threshold: Threshold | None = None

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

    @model_validator(mode="after")
    def one_photo_only(self) -> "IdentifyMultiRequest":
        """One `image` is needed; `frames`, `ir_image` and `challenge_id` have no meaning for a group photo and are refused by name."""
        issues = [(name, "not_allowed") for name, value in (("frames", self.frames), ("ir_image", self.ir_image), ("challenge_id", self.challenge_id)) if value is not None]
        if self.image is None:
            issues.append(("image", "required"))
        if issues:
            raise InvalidRequestException(issues)
        return self

    def to_command(self, tenant_id: str, key_id: str) -> MultiCommand:
        """
        @method IdentifyMultiRequest.to_command
        @story US-API02-019
        """
        return MultiCommand(tenant_id=tenant_id, key_id=key_id, group_id=self.group_id, photos=(self.image or "",), threshold=self.threshold)
