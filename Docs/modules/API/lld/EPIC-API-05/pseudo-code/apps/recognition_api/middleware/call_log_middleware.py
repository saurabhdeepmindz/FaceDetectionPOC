"""
@file     apps/recognition_api/middleware/call_log_middleware.py
@module   Input handling
@description
  Key sign-in: tenant and scope from the key, revoke within 60 seconds.
  In plain words: Key sign-in: tenant and scope from the key, revoke within 60 seconds. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/middleware/call_log_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-002
@subtask  ST-API05-002-BE-03
@contract C-API05-02
"""

class CallLogMiddleware:
    """
    @class CallLogMiddleware
    @story US-API05-002
    @subtask ST-API05-002-BE-03
    @contract C-API05-02
    @owasp A09 AC-SEC-API-05-12
    In plain words: Key sign-in: tenant and scope from the key, revoke within 60 seconds.
    @dependencies AuditService.record, LogMaskingService.filter
    Class RTM: US-API05-002 | ST-API05-002-BE-03 | C-API05-02 | A09 AC-SEC-API-05-12
    """

    def dispatch(self):
        """
        @method CallLogMiddleware.dispatch
        @story US-API05-002
        """
        # TODO: step 1: Call the next layer and measure the outcome. (uses `LogMaskingService.filter`, `AuditService.record`)
        # TODO: step 2: `_entry`: build the entry: request id, tenant (if known), key id (not the secret), route template, status, outcome, time. Control (A09, AC-SEC-API-05-12). (uses `LogMaskingService.filter`, `AuditService.record`)
        # TODO: step 3: Failed key checks are written as security events through `AuditService.record`. (uses `LogMaskingService.filter`, `AuditService.record`)
        # TODO: step 4: `LogMaskingService.filter` is applied; nothing from the body is logged. (uses `LogMaskingService.filter`, `AuditService.record`)
        raise NotImplementedError

    def _entry(self):
        """
        @method CallLogMiddleware._entry
        @story US-API05-002
        """
        # TODO: Every call (accepted or refused) leaves an entry: request id, tenant, key id (not the secret), route, outcome, time
        raise NotImplementedError

