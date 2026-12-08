"""
@file     libs/webhooks/policies/webhook_address_policy.py
@module   Access control
@description
  Optional signed webhook after a matched check.
  In plain words: Optional signed webhook after a matched check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/webhooks/policies/webhook_address_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-013
@subtask  ST-API05-013-BE-11
@contract C-API05-13
"""

class WebhookAddressPolicy:
    """
    @class WebhookAddressPolicy
    @story US-API05-013
    @subtask ST-API05-013-BE-11
    @contract C-API05-13
    @owasp A10 AC-SEC-API-05-15
    In plain words: Optional signed webhook after a matched check.
    @dependencies none
    Class RTM: US-API05-013 | ST-API05-013-BE-11 | C-API05-13 | A10 AC-SEC-API-05-15
    """

    def check(self):
        """
        @method WebhookAddressPolicy.check
        @story US-API05-013
        """
        # TODO: step 1: Control (A10, AC-SEC-API-05-15): the address must be https, have no user info, port 443 (or 8443), and a host name, not an IP literal.
        # TODO: step 2: `_is_public_address`: resolve the host; refuse if any answer is private, loopback, link-local, multicast or reserved (10/8, 172.16/12, 192.168/16, 127/8, 169.254/16, ::1, fc00::/7, fe80::/10).
        # TODO: step 3: The same check runs again at every delivery (against name changes after saving). Redirects are never followed.
        raise NotImplementedError

    def _is_public_address(self):
        """
        @method WebhookAddressPolicy._is_public_address
        @story US-API05-013
        """
        # TODO: A webhook address must be https, chosen by the Tenant Admin, and not internal; delivery has timeout, retry and breaker
        raise NotImplementedError

