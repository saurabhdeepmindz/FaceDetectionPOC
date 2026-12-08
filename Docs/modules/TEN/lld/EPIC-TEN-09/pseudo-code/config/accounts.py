"""
@file     config/accounts.py
@module   Access control
@description
  List the users of the tenant.
  In plain words: List the users of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/config/accounts.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-12
@contract C-TEN09-01
"""

class AccountsSettings:
    """
    @class AccountsSettings
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-12
    @contract C-TEN09-01
    In plain words: List the users of the tenant.
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-12 | C-TEN09-01
    """

    def invite_ttl_days(self):
        """
        @method AccountsSettings.invite_ttl_days
        @story US-TEN09-001
        """
        # TODO: steps of AccountsSettings.invite_ttl_days as the LLD slice describes them
        raise NotImplementedError

    def mail_timeout_seconds(self):
        """
        @method AccountsSettings.mail_timeout_seconds
        @story US-TEN09-001
        """
        # TODO: steps of AccountsSettings.mail_timeout_seconds as the LLD slice describes them
        raise NotImplementedError

    def invite_per_minute(self):
        """
        @method AccountsSettings.invite_per_minute
        @story US-TEN09-001
        """
        # TODO: steps of AccountsSettings.invite_per_minute as the LLD slice describes them
        raise NotImplementedError

    def reset_per_minute(self):
        """
        @method AccountsSettings.reset_per_minute
        @story US-TEN09-001
        """
        # TODO: steps of AccountsSettings.reset_per_minute as the LLD slice describes them
        raise NotImplementedError

    def redeem_per_minute(self):
        """
        @method AccountsSettings.redeem_per_minute
        @story US-TEN09-001
        """
        # TODO: steps of AccountsSettings.redeem_per_minute as the LLD slice describes them
        raise NotImplementedError

