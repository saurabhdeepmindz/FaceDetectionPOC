"""
@file     libs/accounts/repositories/mfa_factor/contract.py
@module   Access control
@description
  List the users of the tenant.
  In plain words: List the users of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/repositories/mfa_factor/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-10
@contract C-TEN09-01
"""

class MfaFactorRepository:
    """
    @class MfaFactorRepository
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-10
    @contract C-TEN09-01
    In plain words: List the users of the tenant.
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-10 | C-TEN09-01
    """

    def active_factor_user_ids(self):
        """
        @method MfaFactorRepository.active_factor_user_ids
        @story US-TEN09-001
        """
        # TODO: steps of MfaFactorRepository.active_factor_user_ids as the LLD slice describes them
        raise NotImplementedError

