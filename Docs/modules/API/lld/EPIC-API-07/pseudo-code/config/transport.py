"""
@file     config/transport.py
@module   Platform security
@description
  require_https. Suggested default 1.2 or higher until B-02 is decided; production profile refuses require_https = false.
  In plain words: require_https. Suggested default 1.2 or higher until B-02 is decided; production profile refuses require_https = false. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/config/transport.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-009
@subtask  ST-API07-009-BE-01
"""

class TransportSettings:
    """
    @class TransportSettings
    @story US-API07-009
    @subtask ST-API07-009-BE-01
    In plain words: require_https. Suggested default 1.2 or higher until B-02 is decided; production profile refuses require_https = false.
    @dependencies none
    Class RTM: US-API07-009 | ST-API07-009-BE-01 | no contract
    """

    def min_tls_version(self):
        """
        @method TransportSettings.min_tls_version
        @story US-API07-009
        """
        # TODO: steps of TransportSettings.min_tls_version as the LLD slice describes them
        raise NotImplementedError

