"""
@file     libs/accounts/policies/email_address_policy.py
@module   Input handling
@description
  EmailAddressPolicy normalise (trim, lower case, 254 limit, no line breaks, no markup) [security].
  In plain words: EmailAddressPolicy normalise (trim, lower case, 254 limit, no line breaks, no markup) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/policies/email_address_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-05
@contract C-TEN09-02
"""

class EmailAddressPolicy:
    """
    @class EmailAddressPolicy
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-05
    @contract C-TEN09-02
    In plain words: EmailAddressPolicy normalise (trim, lower case, 254 limit, no line breaks, no markup) [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-05 | C-TEN09-02
    """

    def run(self):
        """
        @method EmailAddressPolicy.run
        @story US-TEN09-002
        """
        # TODO: steps of EmailAddressPolicy.run as the LLD slice describes them
        raise NotImplementedError

