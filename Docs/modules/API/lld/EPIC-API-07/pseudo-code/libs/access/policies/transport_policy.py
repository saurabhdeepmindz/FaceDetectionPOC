"""
@file     libs/access/policies/transport_policy.py
@module   Platform security
@description
  TransportPolicy check_request. Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge).
  In plain words: TransportPolicy check_request. Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/access/policies/transport_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-009
@subtask  ST-API07-009-BE-02
"""

class TransportPolicy:
    """
    @class TransportPolicy
    @story US-API07-009
    @subtask ST-API07-009-BE-02
    In plain words: TransportPolicy check_request. Refuses a request that arrived over plain HTTP when production profile is on (forwarded protocol header from the trusted edge).
    @dependencies none
    Class RTM: US-API07-009 | ST-API07-009-BE-02 | no contract
    """

    def run(self):
        """
        @method TransportPolicy.run
        @story US-API07-009
        """
        # TODO: steps of TransportPolicy.run as the LLD slice describes them
        raise NotImplementedError

