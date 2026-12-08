"""
@file     libs/policy/repositories/policy_value/contract.py
@module   Access control
@description
  Read the tenant's policy values and allowed ranges (server).
  In plain words: Read the tenant's policy values and allowed ranges (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/libs/policy/repositories/policy_value/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-001
@subtask  ST-TEN06-001-BE-03
@contract C-TEN06-01
"""

class PolicyValueRepository:
    """
    @class PolicyValueRepository
    @story US-TEN06-001
    @subtask ST-TEN06-001-BE-03
    @contract C-TEN06-01
    In plain words: Read the tenant's policy values and allowed ranges (server).
    @dependencies none
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-03 | C-TEN06-01
    """

    def get_by_tenant(self):
        """
        @method PolicyValueRepository.get_by_tenant
        @story US-TEN06-001
        """
        # TODO: steps of PolicyValueRepository.get_by_tenant as the LLD slice describes them
        raise NotImplementedError

    def upsert(self):
        """
        @method PolicyValueRepository.upsert
        @story US-TEN06-001
        """
        # TODO: steps of PolicyValueRepository.upsert as the LLD slice describes them
        raise NotImplementedError

