"""
@file     apps/recognition_api/presenters/check_result_presenter.py
@module   Access control
@description
  Result block for the terminal: recognition result only.
  In plain words: Result block for the terminal: recognition result only. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/presenters/check_result_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-012
@subtask  ST-API05-012-BE-02
@contract C-API05-11
"""

class CheckResultPresenter:
    """
    @class CheckResultPresenter
    @story US-API05-012
    @subtask ST-API05-012-BE-02
    @contract C-API05-11
    In plain words: Result block for the terminal: recognition result only.
    @dependencies CheckResultSchema, ReplyEnvelopePresenter.ok
    Class RTM: US-API05-012 | ST-API05-012-BE-02 | C-API05-11
    """

    def present(self):
        """
        @method CheckResultPresenter.present
        @story US-API05-012
        """
        # TODO: step 1: Take the check result of the pipeline (outcome, employee id, similarity, tier, stage timings, gate figures). (uses `CheckResultSchema`, `ReplyEnvelopePresenter.ok`)
        # TODO: step 2: Copy only the allowed fields; no attendance, shift or late-mark field exists in the schema (AC-API-05-19). (uses `CheckResultSchema`, `ReplyEnvelopePresenter.ok`)
        # TODO: step 3: `_reason_on_no_match`: for a completed non-match return HTTP 200 with `matched` false and the reason, so the terminal can show it (AC-API-05-24); FDAPI records no employee. (uses `CheckResultSchema`, `ReplyEnvelopePresenter.ok`)
        # TODO: step 4: Return the result in the same reply, so no polling is needed (AC-API-05-20). (uses `CheckResultSchema`, `ReplyEnvelopePresenter.ok`)
        raise NotImplementedError

    def _reason_on_no_match(self):
        """
        @method CheckResultPresenter._reason_on_no_match
        @story US-API05-012
        """
        # TODO: steps of CheckResultPresenter._reason_on_no_match as the LLD slice describes them
        raise NotImplementedError

