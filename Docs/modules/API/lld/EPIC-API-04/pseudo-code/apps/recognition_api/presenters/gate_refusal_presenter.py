"""
@file     apps/recognition_api/presenters/gate_refusal_presenter.py
@module   Input handling
@description
  Gate refusal reply, hand-on to the live-person step, fail closed and audit row.
  In plain words: Gate refusal reply, hand-on to the live-person step, fail closed and audit row. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/presenters/gate_refusal_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-002
@subtask  ST-API04-002-BE-03
@contract C-API04-02
"""

class GateRefusalPresenter:
    """
    @class GateRefusalPresenter
    @story US-API04-002
    @subtask ST-API04-002-BE-03
    @contract C-API04-02
    In plain words: Gate refusal reply, hand-on to the live-person step, fail closed and audit row.
    @dependencies GateHintPolicy.hint_for, ReplyEnvelopePresenter.rejected
    Class RTM: US-API04-002 | ST-API04-002-BE-03 | C-API04-02
    """

    def present(self):
        """
        @method GateRefusalPresenter.present
        @story US-API04-002
        """
        # TODO: step 1: Take the exception, the request id and the hint from `GateHintPolicy.hint_for`. (uses `ReplyEnvelopePresenter.rejected` (EPIC-API-05), `GateHintPolicy.hint_for`)
        # TODO: step 2: Build the envelope through the `ReplyEnvelopePresenter` of EPIC-API-05: `outcome` rejected, `data` = `GateFiguresSchema`, `error` = code, message, hint, HTTP 422 (503 for a model failure). (uses `ReplyEnvelopePresenter.rejected` (EPIC-API-05), `GateHintPolicy.hint_for`)
        # TODO: step 3: Only the allowed fields are copied; no stack, no internal text. (uses `ReplyEnvelopePresenter.rejected` (EPIC-API-05), `GateHintPolicy.hint_for`)
        raise NotImplementedError

