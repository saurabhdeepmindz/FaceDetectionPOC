"""
@file     libs/tenants/ports/first_admin_port.py
@module   Input handling
@description
  Platform administrator creates a tenant with limits and a first administrator.
  In plain words: Platform administrator creates a tenant with limits and a first administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/ports/first_admin_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-06
@contract C-PLT01-02
"""

class FirstAdminPort:
    """
    @class FirstAdminPort
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-06
    @contract C-PLT01-02
    In plain words: Platform administrator creates a tenant with limits and a first administrator.
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-06 | C-PLT01-02
    """

    def create_first_admin(self):
        """
        @method FirstAdminPort.create_first_admin
        @story US-PLT01-002
        """
        # TODO: steps of FirstAdminPort.create_first_admin as the LLD slice describes them
        raise NotImplementedError

    def issue_invitation(self):
        """
        @method FirstAdminPort.issue_invitation
        @story US-PLT01-002
        """
        # TODO: steps of FirstAdminPort.issue_invitation as the LLD slice describes them
        raise NotImplementedError

    def cancel_open_invitations(self):
        """
        @method FirstAdminPort.cancel_open_invitations
        @story US-PLT01-002
        """
        # TODO: steps of FirstAdminPort.cancel_open_invitations as the LLD slice describes them
        raise NotImplementedError

    def invitation_state(self):
        """
        @method FirstAdminPort.invitation_state
        @story US-PLT01-002
        """
        # TODO: steps of FirstAdminPort.invitation_state as the LLD slice describes them
        raise NotImplementedError

