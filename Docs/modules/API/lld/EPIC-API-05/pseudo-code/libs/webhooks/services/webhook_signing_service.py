"""
@file     libs/webhooks/services/webhook_signing_service.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/services/webhook_signing_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-13
@contract C-API05-12
"""

class WebhookSigningService:
    """
    @class WebhookSigningService
    @story US-API05-013
    @subtask ST-API05-013-BE-13
    @contract C-API05-12
    @owasp A08 AC-SEC-API-05-15
    In plain words: Optional signed webhook after a matched check.
    @dependencies none
    Class RTM: US-API05-013 | ST-API05-013-BE-13 | C-API05-12 | A08 AC-SEC-API-05-15
    """

    def sign(self):
        """
        @method WebhookSigningService.sign
        @story US-API05-013
        """
        # TODO: A webhook message is signed (HMAC-SHA256 with timestamp) and holds no photo or template
        raise NotImplementedError

