"""
@file     apps/recognition_api/schemas/liveness/challenge_complete_request_schema.py
@module   Device API: live person
@description
  The checked body of POST /v1/faces/challenge-complete: the challenge token and 2 to 5 new photos.
  In plain words: the caller sends the token it was given and a new burst taken while the head turns; nothing else (no group, no person, no threshold).
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-06
@contract C-API03-03
@owasp   A03 AC-SEC-API-03-21
"""
import re
from dataclasses import dataclass

from pydantic import field_validator

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput
from libs.common import InvalidRequestException

TOKEN_FORM = re.compile(r"[A-Za-z0-9_-]{16,128}\Z", re.ASCII)


@dataclass(frozen=True)
class ChallengeCompleteCommand:
    """What the pipeline gets: the tenant and key from the guard, the token and the new photos."""

    tenant_id: str
    key_id: str
    token: str
    photos: tuple[str, ...]


class ChallengeCompleteRequest(PhotoInput):
    """
    @class ChallengeCompleteRequest
    @story US-API03-018
    @subtask ST-API03-018-BE-06
    @contract C-API03-03
    @owasp A03 AC-SEC-API-03-21
    In plain words: `ChallengeCompleteRequest.from_body(body).to_command(tenant_id, key_id)`. `challenge_token` is 16 to 128 plain characters; `frames` must hold
    2 to 5 photos (one `image` is not enough to see a turn); an infrared image and a challenge id are not used here and are refused.
    @dependencies PhotoInput
    Class RTM: US-API03-018 | ST-API03-018-BE-06 | C-API03-03 | A03 AC-SEC-API-03-21
    """

    challenge_token: str

    @field_validator("challenge_token")
    @classmethod
    def token_is_plain(cls, value: str) -> str:
        """
        @method ChallengeCompleteRequest.token_is_plain
        @story US-API03-018
        """
        if TOKEN_FORM.match(value) is None:
            raise ValueError("challenge_token is not valid")
        return value

    def to_command(self, tenant_id: str, key_id: str) -> ChallengeCompleteCommand:
        """
        @method ChallengeCompleteRequest.to_command
        @story US-API03-018
        A body with no `frames`, or with `ir_image` or `challenge_id`, is refused (400, field names only).
        """
        if self.frames is None:
            raise InvalidRequestException([("frames", "required")])
        if self.ir_image is not None or self.challenge_id is not None:
            raise InvalidRequestException([("ir_image" if self.ir_image is not None else "challenge_id", "not_used")])
        return ChallengeCompleteCommand(tenant_id=tenant_id, key_id=key_id, token=self.challenge_token, photos=tuple(self.frames))
