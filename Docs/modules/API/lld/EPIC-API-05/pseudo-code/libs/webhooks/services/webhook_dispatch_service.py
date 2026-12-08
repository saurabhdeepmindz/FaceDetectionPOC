"""
@file     libs/webhooks/services/webhook_dispatch_service.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/services/webhook_dispatch_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-16
@contract C-API05-12
"""

class WebhookDispatchService:
    """
    @class WebhookDispatchService
    @story US-API05-013
    @subtask ST-API05-013-BE-16
    @contract C-API05-12
    In plain words: Optional signed webhook after a matched check.
    @dependencies JobNamesService, WebhookAddressPolicy.check, WebhookDeliveryRepository.add, WebhookRetryPolicy.next_delay, WebhookSenderPort.post, WebhookSigningService.sign
    Class RTM: US-API05-013 | ST-API05-013-BE-16 | C-API05-12
    """

    def enqueue(self):
        """
        @method WebhookDispatchService.enqueue
        @story US-API05-013
        """
        # TODO: step 1: Called after a matched check commits (hook in `CheckPipelineService`, EPIC-API-02). (uses `WebhookDeliveryRepository.add`, `JobNamesService`)
        # TODO: step 2: If the tenant has no enabled setting, return (no row, no job). (uses `WebhookDeliveryRepository.add`, `JobNamesService`)
        # TODO: step 3: Build the message: `event` `check.completed`, `request_id`, `tenant`, `group_id`, `outcome`, `employee_id`, `similarity`, `occurred_at`. No photo, no template. (uses `WebhookDeliveryRepository.add`, `JobNamesService`)
        # TODO: step 4: Write the delivery row `queued`; queue the job `webhook_delivery` (plain data, schema in `JobNamesService`). (uses `WebhookDeliveryRepository.add`, `JobNamesService`)
        raise NotImplementedError

    def deliver(self):
        """
        @method WebhookDispatchService.deliver
        @story US-API05-013
        """
        # TODO: step 1: Re-check the address; decrypt the secret with `SecretCipherService.decrypt`. (uses `WebhookAddressPolicy.check`, `WebhookSigningService.sign`, `WebhookSenderPort.post`, `WebhookRetryPolicy.next_delay`)
        # TODO: step 2: Control (A08, AC-SEC-API-05-15): `WebhookSigningService.sign` computes HMAC-SHA256 over timestamp, a dot and the body (headers `X-FDAPI-Timestamp` and `X-FDAPI-Signature: sha256=<hex>`). (uses `WebhookAddressPolicy.check`, `WebhookSigningService.sign`, `WebhookSenderPort.post`, `WebhookRetryPolicy.next_delay`)
        # TODO: step 3: Post through `WebhookSenderPort.post` (adapter over `OutsideCallService`: timeout, back-off, breaker). (uses `WebhookAddressPolicy.check`, `WebhookSigningService.sign`, `WebhookSenderPort.post`, `WebhookRetryPolicy.next_delay`)
        # TODO: step 4: `_record`: mark the row sent, or retrying with `next_attempt_at` from `WebhookRetryPolicy.next_delay`, or failed when `is_expired` (24 hours). (uses `WebhookAddressPolicy.check`, `WebhookSigningService.sign`, `WebhookSenderPort.post`, `WebhookRetryPolicy.next_delay`)
        raise NotImplementedError

    def _record(self):
        """
        @method WebhookDispatchService._record
        @story US-API05-013
        """
        # TODO: steps of WebhookDispatchService._record as the LLD slice describes them
        raise NotImplementedError

