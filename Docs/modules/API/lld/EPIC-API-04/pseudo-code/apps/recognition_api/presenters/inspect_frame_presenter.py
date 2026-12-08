"""
@file     apps/recognition_api/presenters/inspect_frame_presenter.py
@module   Configuration and delivery
@description
  Inspect-frame guidance call.
  In plain words: Inspect-frame guidance call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/presenters/inspect_frame_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-005
@subtask  ST-API04-005-BE-05
@contract C-API04-05
"""

class InspectFramePresenter:
    """
    @class InspectFramePresenter
    @story US-API04-005
    @subtask ST-API04-005-BE-05
    @contract C-API04-05
    @owasp A02 AC-SEC-API-04-07
    In plain words: Inspect-frame guidance call.
    @dependencies LogMaskingService.filter, ReplyEnvelopePresenter.ok
    Class RTM: US-API04-005 | ST-API04-005-BE-05 | C-API04-05 | A02 AC-SEC-API-04-07
    """

    def present(self):
        """
        @method InspectFramePresenter.present
        @story US-API04-005
        """
        # TODO: step 1: Control (A02, A09, AC-SEC-API-04-07): copy only the allowed fields: ready flag, code, hint and the figures. No image, template, key or tenant detail. (uses `ReplyEnvelopePresenter.ok` (EPIC-API-05), `LogMaskingService.filter`)
        # TODO: step 2: Wrap in the standard envelope (EPIC-API-05) with the request id. (uses `ReplyEnvelopePresenter.ok` (EPIC-API-05), `LogMaskingService.filter`)
        # TODO: step 3: `LogMaskingService.filter` keeps the same fields out of the logs. (uses `ReplyEnvelopePresenter.ok` (EPIC-API-05), `LogMaskingService.filter`)
        raise NotImplementedError

