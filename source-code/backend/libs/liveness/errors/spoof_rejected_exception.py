"""
@file     libs/liveness/errors/spoof_rejected_exception.py
@module   Device API: live person
@description
  Raised when a live-person check finds a spoof: the code, a short message and a hint from the one reply policy.
  In plain words: no threshold, model name or internal limit is ever in the text.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/errors/spoof_rejected_exception.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-02
@owasp   A05 AC-SEC-API-03-17
"""

from libs.common import BaseApiException, RejectionReplyPolicy


class SpoofRejectedException(BaseApiException):
    """
    @class SpoofRejectedException
    @story US-API03-003
    @subtask ST-API03-003-BE-02
    @owasp A05 AC-SEC-API-03-17
    In plain words: HTTP 422 with the spoof code; the message and hint come from `RejectionReplyPolicy`.
    @dependencies BaseApiException, RejectionReplyPolicy
    Class RTM: US-API03-003 | ST-API03-003-BE-02 | no contract | A05 AC-SEC-API-03-17
    """

    http_status = 422

    def __init__(self, code: str) -> None:
        reply = RejectionReplyPolicy().reply_for(code)
        super().__init__(reply.hint)
        self.code, self.message = reply.code, reply.message
        self.args = (reply.code,)
