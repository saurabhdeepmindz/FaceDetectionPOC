"""
@file     libs/api_keys/ports/tenant_limit_port.py
@module   Access control
@description
  List the tenant's API keys (server).
  In plain words: List the tenant's API keys (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/ports/tenant_limit_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-07
@contract C-TEN05-01
"""

class TenantLimitPort:
    """
    @class TenantLimitPort
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-07
    @contract C-TEN05-01
    In plain words: List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-07 | C-TEN05-01
    """

    def get_max_rpm(self):
        """
        @method TenantLimitPort.get_max_rpm
        @story US-TEN05-001
        """
        # TODO: steps of TenantLimitPort.get_max_rpm as the LLD slice describes them
        raise NotImplementedError

