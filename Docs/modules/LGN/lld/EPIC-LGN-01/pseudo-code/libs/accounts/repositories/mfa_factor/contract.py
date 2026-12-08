"""
@file     libs/accounts/repositories/mfa_factor/contract.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/mfa_factor/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-11
@contract C-LGN01-02, C-LGN01-09
"""

class MfaFactorRepository:
    """
    @class MfaFactorRepository
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-11
    @contract C-LGN01-02, C-LGN01-09
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-11 | C-LGN01-02, C-LGN01-09
    """

    def get_active(self):
        """
        @method MfaFactorRepository.get_active
        @story US-LGN01-002
        """
        # TODO: steps of MfaFactorRepository.get_active as the LLD slice describes them
        raise NotImplementedError

    def replace_factor(self):
        """
        @method MfaFactorRepository.replace_factor
        @story US-LGN01-002
        """
        # TODO: steps of MfaFactorRepository.replace_factor as the LLD slice describes them
        raise NotImplementedError

