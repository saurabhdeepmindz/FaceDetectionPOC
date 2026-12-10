"""
@file     libs/pipeline/errors/head_turn_required_exception.py
@module   Device API: live person
@description
  The refusal that asks for a head turn: HTTP 422, code HEAD_TURN_CHALLENGE_REQUIRED, with the challenge in `details`.
  In plain words: not a spoof verdict; the caller shows the instruction and sends the new photos with the token.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-05
@contract C-API03-03
"""
from libs.common import RejectionReplyPolicy
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException

CODE = "HEAD_TURN_CHALLENGE_REQUIRED"
COMPLETE_ROUTE = "/v1/faces/challenge-complete"


class HeadTurnRequiredException(PhotoRejectedException):
    """
    @class HeadTurnRequiredException
    @story US-API03-018
    @subtask ST-API03-018-BE-05
    @contract C-API03-03
    In plain words: built from the issued challenge; `details` holds `challenge_token`, `direction`, `required_yaw_change_deg`, `expires_in_seconds`, `instruction` and
    `complete_route`, all fixed values. The standard message and hint of the code are used.
    @dependencies PhotoRejectedException, RejectionReplyPolicy
    Class RTM: US-API03-018 | ST-API03-018-BE-05 | C-API03-03
    """

    def __init__(self, token: str, direction: str, required_yaw_change: float, expires_in_seconds: int, instruction: str) -> None:
        reply = RejectionReplyPolicy().reply_for(CODE)
        super().__init__(CODE, reply.message, reply.hint)
        self.details = {"challenge_token": token, "direction": direction, "required_yaw_change_deg": required_yaw_change,
                        "expires_in_seconds": expires_in_seconds, "instruction": instruction, "complete_route": COMPLETE_ROUTE}
