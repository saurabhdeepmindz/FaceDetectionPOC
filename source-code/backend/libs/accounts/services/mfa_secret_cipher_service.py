"""
@file     libs/accounts/services/mfa_secret_cipher_service.py
@module   Session and credentials
@description
  Seals and opens the authenticator-app secret of one person.
  In plain words: the secret is sealed with the person's own context, so a sealed secret of one person cannot be opened as another's.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/mfa_secret_cipher_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-04
@contract C-LGN01-08, C-LGN01-09
@owasp   A02 AC-SEC-LGN-01-14
"""
import uuid

from libs.common import SecretCipherService


class MfaSecretCipher:
    """
    @class MfaSecretCipher
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-04
    @contract C-LGN01-08, C-LGN01-09
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: `encrypt(secret, user_id)` and `decrypt(blob, user_id)`; the context is `mfa:<user id>`, the same one MfaService uses, so a stored factor opens for sign-in.
    @dependencies SecretCipherService
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-04 | C-LGN01-08, C-LGN01-09 | A02 AC-SEC-LGN-01-14
    """

    def __init__(self, cipher: SecretCipherService) -> None:
        self._cipher = cipher

    @staticmethod
    def _context(user_id: uuid.UUID) -> str:
        return f"mfa:{user_id}"

    def encrypt(self, secret: str, user_id: uuid.UUID) -> str:
        """
        @method MfaSecretCipher.encrypt
        @story US-LGN01-009
        The sealed text of the secret; the secret itself is never stored.
        """
        return self._cipher.encrypt(secret, self._context(user_id))

    def decrypt(self, blob: str, user_id: uuid.UUID) -> str:
        """
        @method MfaSecretCipher.decrypt
        @story US-LGN01-009
        The secret, or ValueError when the blob is damaged or belongs to another person.
        """
        return self._cipher.decrypt(blob, self._context(user_id))
