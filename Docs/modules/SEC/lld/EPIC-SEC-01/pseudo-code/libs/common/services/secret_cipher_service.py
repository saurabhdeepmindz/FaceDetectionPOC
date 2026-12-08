"""
@file     libs/common/services/secret_cipher_service.py
@module   Session and credentials
@description
  AES-256-GCM, key from settings (key service).
  In plain words: AES-256-GCM, key from settings (key service). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/secret_cipher_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-01
"""

class SecretCipherService:
    """
    @class SecretCipherService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-01
    In plain words: AES-256-GCM, key from settings (key service).
    @dependencies none
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-01 | no contract
    """

    def encrypt(self, plain):
        """
        @method SecretCipherService.encrypt
        @story US-SEC01-016
        """
        # TODO: steps of SecretCipherService.encrypt as the LLD slice describes them
        raise NotImplementedError

    def decrypt(self, blob):
        """
        @method SecretCipherService.decrypt
        @story US-SEC01-016
        """
        # TODO: steps of SecretCipherService.decrypt as the LLD slice describes them
        raise NotImplementedError

