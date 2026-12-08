"""
@file     libs/presence_gate/errors/gate_refusal_exception.py
@module   Device API: presence gate
@description
  The base of the gate refusals.
  In plain words: HTTP 422 with the code of the rule; message and hint from the shared reply policy; the figures are kept for the log and the reply.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/errors/gate_refusal_exception.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-04
@contract C-API04-01
"""

from libs.common import BaseApiException, RejectionReplyPolicy
from libs.presence_gate.models.gate_result_model import GateFigures


class GateRefusalException(BaseApiException):
    """
    @class GateRefusalException
    @story US-API04-001
    @subtask ST-API04-001-BE-04
    @contract C-API04-01
    In plain words: HTTP 422; each subclass sets `code`; `figures` is what the gate measured; message and hint are fixed texts.
    @dependencies BaseApiException, RejectionReplyPolicy, GateFigures
    Class RTM: US-API04-001 | ST-API04-001-BE-04 | C-API04-01
    """

    http_status = 422

    def __init__(self, figures: GateFigures | None = None) -> None:
        reply = RejectionReplyPolicy().reply_for(self.code)
        super().__init__(reply.hint)
        self.message, self.figures = reply.message, figures or GateFigures()
