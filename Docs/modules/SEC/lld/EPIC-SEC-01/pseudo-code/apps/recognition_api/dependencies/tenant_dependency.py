"""
@file     apps/recognition_api/dependencies/tenant_dependency.py
@module   Access control
@description
  returns the  from the key.
  In plain words: returns the  from the key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/tenant_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-03
"""

class TenantDependency:
    """
    @class TenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-03
    In plain words: returns the  from the key.
    @dependencies none
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-03 | no contract
    """

    def __call__(self, principal):
        """
        @method TenantDependency.__call__
        @story US-SEC01-002
        """
        # TODO: steps of TenantDependency.__call__ as the LLD slice describes them
        raise NotImplementedError

