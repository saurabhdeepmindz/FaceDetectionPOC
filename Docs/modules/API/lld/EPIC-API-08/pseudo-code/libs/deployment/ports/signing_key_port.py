"""
@file     libs/deployment/ports/signing_key_port.py
@module   Platform security
@description
  public_key. Private key from the pipeline secret store; public key is inside the package.
  In plain words: public_key. Private key from the pipeline secret store; public key is inside the package. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/deployment/ports/signing_key_port.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-009
@subtask  ST-API08-009-BE-04
@contract C-API08-06
"""

class SigningKeyPort:
    """
    @class SigningKeyPort
    @story US-API08-009
    @subtask ST-API08-009-BE-04
    @contract C-API08-06
    In plain words: public_key. Private key from the pipeline secret store; public key is inside the package.
    @dependencies none
    Class RTM: US-API08-009 | ST-API08-009-BE-04 | C-API08-06
    """

    def private_key(self):
        """
        @method SigningKeyPort.private_key
        @story US-API08-009
        """
        # TODO: steps of SigningKeyPort.private_key as the LLD slice describes them
        raise NotImplementedError

