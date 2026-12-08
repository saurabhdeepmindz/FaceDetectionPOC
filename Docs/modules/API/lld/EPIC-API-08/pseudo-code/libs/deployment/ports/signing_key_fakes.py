"""
@file     libs/deployment/ports/signing_key_fakes.py
@module   Platform security
@description
  public_key. Test stand-in.
  In plain words: public_key. Test stand-in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/deployment/ports/signing_key_fakes.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-009
@subtask  ST-API08-009-BE-05
@contract C-API08-06
"""

class InMemorySigningKey:
    """
    @class InMemorySigningKey
    @story US-API08-009
    @subtask ST-API08-009-BE-05
    @contract C-API08-06
    In plain words: public_key. Test stand-in.
    @dependencies none
    Class RTM: US-API08-009 | ST-API08-009-BE-05 | C-API08-06
    """

    def private_key(self):
        """
        @method InMemorySigningKey.private_key
        @story US-API08-009
        """
        # TODO: steps of InMemorySigningKey.private_key as the LLD slice describes them
        raise NotImplementedError

