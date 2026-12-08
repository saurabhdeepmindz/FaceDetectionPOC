"""
@file     libs/api_keys/services/key_audit_service.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/services/key_audit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-07
@contract C-TEN05-02
"""

class KeyAuditService:
    """
    @class KeyAuditService
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-07
    @contract C-TEN05-02
    @owasp A02 AC-SEC-TEN-12-05
    @owasp A09 AC-SEC-TEN-12-12
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-07 | C-TEN05-02 | A02 AC-SEC-TEN-12-05; A09 AC-SEC-TEN-12-12
    """

    def record_created(self):
        """
        @method KeyAuditService.record_created
        @story US-TEN05-002
        """
        # TODO: The audit entry holds name and prefix, never the secret
        raise NotImplementedError

    def record_revoked(self):
        """
        @method KeyAuditService.record_revoked
        @story US-TEN05-002
        """
        # TODO: The audit entry holds name and prefix, never the secret
        raise NotImplementedError

    def record_refused(self):
        """
        @method KeyAuditService.record_refused
        @story US-TEN05-002
        """
        # TODO: The audit entry holds name and prefix, never the secret
        raise NotImplementedError

