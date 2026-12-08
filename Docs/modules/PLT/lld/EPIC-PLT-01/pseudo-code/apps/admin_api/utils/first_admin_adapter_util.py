"""
@file     apps/admin_api/utils/first_admin_adapter_util.py
@module   Input handling
@description
  Platform administrator creates a tenant with limits and a first administrator.
  In plain words: Platform administrator creates a tenant with limits and a first administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/utils/first_admin_adapter_util.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-07
@contract C-PLT01-02
"""

class FirstAdminAdapter:
    """
    @class FirstAdminAdapter
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-07
    @contract C-PLT01-02
    @owasp A02 AC-SEC-PLT-05-06
    In plain words: Platform administrator creates a tenant with limits and a first administrator.
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-07 | C-PLT01-02 | A02 AC-SEC-PLT-05-06
    """

    def create_first_admin(self):
        """
        @method FirstAdminAdapter.create_first_admin
        @story US-PLT01-002
        """
        # TODO: The Super Administrator never sees the invitation link; the account side keeps only its hash
        raise NotImplementedError

    def issue_invitation(self):
        """
        @method FirstAdminAdapter.issue_invitation
        @story US-PLT01-002
        """
        # TODO: The Super Administrator never sees the invitation link; the account side keeps only its hash
        raise NotImplementedError

    def cancel_open_invitations(self):
        """
        @method FirstAdminAdapter.cancel_open_invitations
        @story US-PLT01-002
        """
        # TODO: The Super Administrator never sees the invitation link; the account side keeps only its hash
        raise NotImplementedError

    def invitation_state(self):
        """
        @method FirstAdminAdapter.invitation_state
        @story US-PLT01-002
        """
        # TODO: The Super Administrator never sees the invitation link; the account side keeps only its hash
        raise NotImplementedError

