"""
@file     libs/api_keys/ports/tenant_state_port.py
@module   Audit and logging
@description
  Check a presented key: hash, scope, cache, last used, refusals.
  In plain words: Check a presented key: hash, scope, cache, last used, refusals. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/ports/tenant_state_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-004
@subtask  ST-TEN05-004-BE-02
@contract C-TEN05-07
"""

class TenantStatePort:
    """
    @class TenantStatePort
    @story US-TEN05-004
    @subtask ST-TEN05-004-BE-02
    @contract C-TEN05-07
    In plain words: Check a presented key: hash, scope, cache, last used, refusals.
    @dependencies none
    Class RTM: US-TEN05-004 | ST-TEN05-004-BE-02 | C-TEN05-07
    """

    def is_active(self):
        """
        @method TenantStatePort.is_active
        @story US-TEN05-004
        """
        # TODO: steps of TenantStatePort.is_active as the LLD slice describes them
        raise NotImplementedError

