"""
@file     libs/accounts/policies/last_super_admin_policy.py
@module   Configuration and delivery
@description
  Super Administrator: change the role of another platform administrator.
  In plain words: Super Administrator: change the role of another platform administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/accounts/policies/last_super_admin_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-005
@subtask  ST-PLT04-005-BE-02
@contract C-PLT04-05, C-PLT04-06
"""

class LastSuperAdminPolicy:
    """
    @class LastSuperAdminPolicy
    @story US-PLT04-005
    @subtask ST-PLT04-005-BE-02
    @contract C-PLT04-05, C-PLT04-06
    @owasp A01 AC-SEC-PLT-08-03
    @owasp A04 AC-SEC-PLT-08-12
    In plain words: Super Administrator: change the role of another platform administrator.
    @dependencies none
    Class RTM: US-PLT04-005 | ST-PLT04-005-BE-02 | C-PLT04-05, C-PLT04-06 | A01 AC-SEC-PLT-08-03; A04 AC-SEC-PLT-08-12
    """

    def assert_allowed(self):
        """
        @method LastSuperAdminPolicy.assert_allowed
        @story US-PLT04-005
        """
        # TODO: The last-Super-Administrator rule itself (locked accounts do not count)
        raise NotImplementedError

