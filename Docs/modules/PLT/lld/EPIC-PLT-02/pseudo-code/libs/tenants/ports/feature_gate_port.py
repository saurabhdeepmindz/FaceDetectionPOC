"""
@file     libs/tenants/ports/feature_gate_port.py
@module   Session and credentials
@description
  A capability switched off for a tenant is refused on every route.
  In plain words: A capability switched off for a tenant is refused on every route. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/ports/feature_gate_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-02
"""

class FeatureGatePort:
    """
    @class FeatureGatePort
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-02
    In plain words: A capability switched off for a tenant is refused on every route.
    @dependencies none
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-02 | no contract
    """

    def is_enabled(self):
        """
        @method FeatureGatePort.is_enabled
        @story US-PLT02-007
        """
        # TODO: steps of FeatureGatePort.is_enabled as the LLD slice describes them
        raise NotImplementedError

    def require_enabled(self):
        """
        @method FeatureGatePort.require_enabled
        @story US-PLT02-007
        """
        # TODO: steps of FeatureGatePort.require_enabled as the LLD slice describes them
        raise NotImplementedError

