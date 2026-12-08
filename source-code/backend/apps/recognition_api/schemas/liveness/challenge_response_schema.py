"""
@file     apps/recognition_api/schemas/liveness/challenge_response_schema.py
@module   Device API: live person
@description
  The reply of the challenge route.
  In plain words: `{request_id, data: {challenge_id, expires_at, flash_sequence}, error: null}`; only named fields.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/challenge_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-03
@contract C-API03-02
"""

from pydantic import ConfigDict, Field

from libs.common import StrictRequestModel
from libs.liveness import IssuedChallenge


class ChallengeData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    challenge_id: str = Field(min_length=8, max_length=128)
    expires_at: str
    flash_sequence: list[str] | None = None


class ChallengeResponse(StrictRequestModel):
    """
    @class ChallengeResponse
    @story US-API03-006
    @subtask ST-API03-006-BE-03
    @contract C-API03-02
    In plain words: `from_challenge` builds the reply from the issued challenge; the tenant is never in it.
    @dependencies IssuedChallenge
    Class RTM: US-API03-006 | ST-API03-006-BE-03 | C-API03-02
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    data: ChallengeData
    error: None = None

    @classmethod
    def from_challenge(cls, issued: IssuedChallenge, request_id: str) -> "ChallengeResponse":
        """
        @method ChallengeResponse.from_challenge
        @story US-API03-006
        """
        flash = list(issued.flash_sequence) if issued.flash_sequence else None
        data = ChallengeData(challenge_id=issued.challenge_id, expires_at=issued.expires_at.isoformat(), flash_sequence=flash)
        return cls(request_id=request_id, data=data)
