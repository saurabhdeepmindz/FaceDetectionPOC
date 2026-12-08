"""
@file     libs/accounts/services/password_hash_service.py
@module   Session and credentials
@description
  Argon2id with salt.
  In plain words: Argon2id with salt. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/password_hash_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-06
"""

class PasswordHashService:
    """
    @class PasswordHashService
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-06
    @owasp A02 AC-SEC-PLT-07
    In plain words: Argon2id with salt.
    @dependencies argon2-cffi
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-06 | no contract | A02 AC-SEC-PLT-07
    """

    def hash(self, password):
        """
        @method PasswordHashService.hash
        @story US-SEC01-013
        """
        # TODO: step 1: Argon2id with a random salt; parameters in settings; `needs_rehash` on sign-in (uses `argon2-cffi`)
        raise NotImplementedError

    def verify(self, password, stored):
        """
        @method PasswordHashService.verify
        @story US-SEC01-013
        """
        # TODO: Passwords stored as Argon2id hashes
        raise NotImplementedError

    def needs_rehash(self, stored):
        """
        @method PasswordHashService.needs_rehash
        @story US-SEC01-013
        """
        # TODO: Passwords stored as Argon2id hashes
        raise NotImplementedError

