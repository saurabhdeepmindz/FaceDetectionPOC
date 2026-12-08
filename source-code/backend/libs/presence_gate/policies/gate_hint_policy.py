"""
@file     libs/presence_gate/policies/gate_hint_policy.py
@module   Device API: presence gate
@description
  The one-line hint that guides a person for each gate code.
  In plain words: texts come from the shared reply policy; a frame that passes gets a ready hint.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/gate_hint_policy.py
@lld-synced v0.1
@status   built
@story    US-API04-002
@subtask  ST-API04-002-BE-02
@contract C-API04-02
"""

from libs.common import RejectionReplyPolicy

READY = "Hold still."


class GateHintPolicy:
    """
    @class GateHintPolicy
    @story US-API04-002
    @subtask ST-API04-002-BE-02
    @contract C-API04-02
    In plain words: `hint_for(code)` is the fixed hint of the gate code; None gives the ready hint. No number is ever in a hint.
    @dependencies RejectionReplyPolicy
    Class RTM: US-API04-002 | ST-API04-002-BE-02 | C-API04-02
    """

    def hint_for(self, code: str | None) -> str:
        """
        @method GateHintPolicy.hint_for
        @story US-API04-002
        """
        return READY if code is None else RejectionReplyPolicy().reply_for(code).hint
