"""
@file     libs/webhooks/services/webhook_setting_service.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/services/webhook_setting_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-15
@contract C-API05-13
"""

class WebhookSettingService:
    """
    @class WebhookSettingService
    @story US-API05-013
    @subtask ST-API05-013-BE-15
    @contract C-API05-13
    In plain words: Optional signed webhook after a matched check.
    @dependencies AuditService.record, SecretCipherService.encrypt, WebhookAddressPolicy.check
    Class RTM: US-API05-013 | ST-API05-013-BE-15 | C-API05-13
    """

    def save(self):
        """
        @method WebhookSettingService.save
        @story US-API05-013
        """
        # TODO: step 1: Only a Tenant Admin session reaches it (route guard; the address is chosen by the admin, never by a device call). (uses `WebhookAddressPolicy.check`, `SecretCipherService.encrypt`, `AuditService.record`)
        # TODO: step 2: Call `WebhookAddressPolicy.check`; refused address gives 400 naming the field. (uses `WebhookAddressPolicy.check`, `SecretCipherService.encrypt`, `AuditService.record`)
        # TODO: step 3: Control (A02): `SecretCipherService.encrypt` the secret before it is stored; the secret is never returned or logged. (uses `WebhookAddressPolicy.check`, `SecretCipherService.encrypt`, `AuditService.record`)
        # TODO: step 4: Save the setting and an audit entry in one transaction. (uses `WebhookAddressPolicy.check`, `SecretCipherService.encrypt`, `AuditService.record`)
        raise NotImplementedError

    def get(self):
        """
        @method WebhookSettingService.get
        @story US-API05-013
        """
        # TODO: steps of WebhookSettingService.get as the LLD slice describes them
        raise NotImplementedError

