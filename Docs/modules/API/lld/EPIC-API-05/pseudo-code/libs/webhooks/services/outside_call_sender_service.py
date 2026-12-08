"""
@file     libs/webhooks/services/outside_call_sender_service.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/services/outside_call_sender_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-18
@contract C-API05-12
"""

class OutsideCallSenderService:
    """
    @class OutsideCallSenderService
    @story US-API05-013
    @subtask ST-API05-013-BE-18
    @contract C-API05-12
    In plain words: Optional signed webhook after a matched check.
    @dependencies OutsideCallService.call
    Class RTM: US-API05-013 | ST-API05-013-BE-18 | C-API05-12
    """

    def post(self):
        """
        @method OutsideCallSenderService.post
        @story US-API05-013
        """
        # TODO: step 1: Control (A10): `OutsideCallService.call` with a connect timeout of 3 s and a read timeout of 5 s, growing retry, breaker and call cap (AC-SEC-PLT-52, 53); no redirect; the reply body is not stored. (uses `OutsideCallService.call` (EPIC-SEC-01))
        raise NotImplementedError

