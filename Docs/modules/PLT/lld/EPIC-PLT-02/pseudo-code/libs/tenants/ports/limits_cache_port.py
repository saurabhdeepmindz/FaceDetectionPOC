"""
@file     libs/tenants/ports/limits_cache_port.py
@module   Session and credentials
@description
  A saved change applies from the next request and is recorded.
  In plain words: A saved change applies from the next request and is recorded. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/ports/limits_cache_port.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-004
@subtask  ST-PLT02-004-BE-02
"""

class LimitsCachePort:
    """
    @class LimitsCachePort
    @story US-PLT02-004
    @subtask ST-PLT02-004-BE-02
    In plain words: A saved change applies from the next request and is recorded.
    @dependencies none
    Class RTM: US-PLT02-004 | ST-PLT02-004-BE-02 | no contract
    """

    def invalidate(self):
        """
        @method LimitsCachePort.invalidate
        @story US-PLT02-004
        """
        # TODO: steps of LimitsCachePort.invalidate as the LLD slice describes them
        raise NotImplementedError

