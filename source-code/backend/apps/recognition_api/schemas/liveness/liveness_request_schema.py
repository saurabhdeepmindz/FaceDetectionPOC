"""
@file     apps/recognition_api/schemas/liveness/liveness_request_schema.py
@module   Device API: live person
@description
  The body of POST /v1/faces/liveness.
  In plain words: photos (2 to 5 frames or one image), an optional infrared image and challenge; every field checked, unknown fields refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/liveness_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API03-010
@subtask  ST-API03-010-BE-01
@contract C-API03-01
"""

from dataclasses import dataclass

from apps.recognition_api.schemas.common.photo_input_schema import PhotoInput


@dataclass(frozen=True)
class LivenessCommand:
    """What the standalone pipeline gets: the checked request plus the tenant and key from the guard."""

    tenant_id: str
    key_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None


class LivenessRequest(PhotoInput):
    """
    @class LivenessRequest
    @story US-API03-010
    @subtask ST-API03-010-BE-01
    @contract C-API03-01
    @owasp A03 AC-SEC-API-03-04
    @owasp A10 AC-SEC-API-03-06
    In plain words: `LivenessRequest.from_body(body).to_command(tenant_id, key_id)`. It adds no field to `PhotoInput`: a web address where an image is
    expected is INVALID_IMAGE (the server never fetches one); the tenant is never in the body.
    @dependencies PhotoInput
    Class RTM: US-API03-010 | ST-API03-010-BE-01 | C-API03-01 | A03 AC-SEC-API-03-04, A10 AC-SEC-API-03-06
    """

    def to_command(self, tenant_id: str, key_id: str) -> LivenessCommand:
        """
        @method LivenessRequest.to_command
        @story US-API03-010
        """
        return LivenessCommand(tenant_id=tenant_id, key_id=key_id, photos=tuple(self.photos()), ir_image=self.ir_image, challenge_id=self.challenge_id)
