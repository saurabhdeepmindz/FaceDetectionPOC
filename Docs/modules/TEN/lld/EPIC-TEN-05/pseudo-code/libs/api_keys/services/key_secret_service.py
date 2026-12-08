"""
@file     libs/api_keys/services/key_secret_service.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/services/key_secret_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-02
@contract C-TEN05-02
"""

class KeySecretService:
    """
    @class KeySecretService
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-02
    @contract C-TEN05-02
    @owasp A02 AC-SEC-TEN-12-05
    @owasp A02 AC-SEC-TEN-12-07
    @owasp A07 AC-SEC-TEN-12-04
    In plain words: Create an API key and return the secret once (server).
    @dependencies KeyFormatPolicy.compose
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-02 | C-TEN05-02 | A02 AC-SEC-TEN-12-05; A02 AC-SEC-TEN-12-07; A07 AC-SEC-TEN-12-04
    """

    def generate(self):
        """
        @method KeySecretService.generate
        @story US-TEN05-002
        """
        # TODO: step 1: Ask the secure token helper for at least 32 random characters (B-04) (uses secure token helper (EPIC-SEC-01))
        # TODO: step 2: Compose the presented key `<key_id>.<secret>` (B-01) (uses `KeyFormatPolicy.compose`)
        # TODO: step 3: Hash the presented key with SHA-256 and return the hash with the secret; the caller stores only the hash (uses `KeySecretService.hash_secret`)
        raise NotImplementedError

    def hash_secret(self):
        """
        @method KeySecretService.hash_secret
        @story US-TEN05-002
        """
        # TODO: Only the SHA-256 hash of the full key is stored; the secret is in no table, cache entry, log, audit entry or error body
        raise NotImplementedError

    def matches(self):
        """
        @method KeySecretService.matches
        @story US-TEN05-002
        """
        # TODO: Only the SHA-256 hash of the full key is stored; the secret is in no table, cache entry, log, audit entry or error body
        raise NotImplementedError

