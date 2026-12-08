"""
@file     libs/webhooks/policies/webhook_retry_policy.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/policies/webhook_retry_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-12
@contract C-API05-12
"""

class WebhookRetryPolicy:
    """
    @class WebhookRetryPolicy
    @story US-API05-013
    @subtask ST-API05-013-BE-12
    @contract C-API05-12
    In plain words: Optional signed webhook after a matched check.
    @dependencies none
    Class RTM: US-API05-013 | ST-API05-013-BE-12 | C-API05-12
    """

    def next_delay(self):
        """
        @method WebhookRetryPolicy.next_delay
        @story US-API05-013
        """
        # TODO: steps of WebhookRetryPolicy.next_delay as the LLD slice describes them
        raise NotImplementedError

    def is_expired(self):
        """
        @method WebhookRetryPolicy.is_expired
        @story US-API05-013
        """
        # TODO: steps of WebhookRetryPolicy.is_expired as the LLD slice describes them
        raise NotImplementedError

