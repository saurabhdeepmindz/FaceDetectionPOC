"""
@file     libs/common/policies/no_store_policy.py
@module   Configuration and delivery
@description
  the header set of section 6.5;  (every route except health).
  In plain words: the header set of section 6.5;  (every route except health). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/no_store_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-01
"""

class NoStorePolicy:
    """
    @class NoStorePolicy
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-01
    @owasp A02 AC-SEC-PLT-10
    In plain words: the header set of section 6.5;  (every route except health).
    @dependencies none
    Class RTM: US-SEC01-021 | ST-SEC01-021-BE-01 | no contract | A02 AC-SEC-PLT-10
    """

    def applies(self, path):
        """
        @method NoStorePolicy.applies
        @story US-SEC01-021
        """
        # TODO: No-store on every response except health
        raise NotImplementedError

