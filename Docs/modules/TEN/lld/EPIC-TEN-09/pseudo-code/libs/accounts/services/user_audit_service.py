"""
@file     libs/accounts/services/user_audit_service.py
@module   Input handling
@description
  Invite a colleague with a role.
  In plain words: Invite a colleague with a role. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/services/user_audit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-10
@contract C-TEN09-02
"""

class UserAuditService:
    """
    @class UserAuditService
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-10
    @contract C-TEN09-02
    @owasp A09 AC-SEC-TEN-16-15
    In plain words: Invite a colleague with a role.
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-10 | C-TEN09-02 | A09 AC-SEC-TEN-16-15
    """

    def record_event(self):
        """
        @method UserAuditService.record_event
        @story US-TEN09-002
        """
        # TODO: Invite, resend, cancel, reset and each refusal are audited: who, what, which user, when, result
        raise NotImplementedError

