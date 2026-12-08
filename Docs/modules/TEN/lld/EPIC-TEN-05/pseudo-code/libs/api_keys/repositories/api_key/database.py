"""
@file     libs/api_keys/repositories/api_key/database.py
@module   Access control
@description
  DatabaseApiKeyRepository the same eight methods.
  In plain words: DatabaseApiKeyRepository the same eight methods. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/libs/api_keys/repositories/api_key/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-05
@contract C-TEN05-01
"""

class DatabaseApiKeyRepository:
    """
    @class DatabaseApiKeyRepository
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-05
    @contract C-TEN05-01
    @owasp A01 AC-SEC-TEN-12-02
    In plain words: DatabaseApiKeyRepository the same eight methods.
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-05 | C-TEN05-01 | A01 AC-SEC-TEN-12-02
    """

    def run(self):
        """
        @method DatabaseApiKeyRepository.run
        @story US-TEN05-001
        """
        # TODO: Every query of a key carries the tenant filter; revoke of a key of another tenant is NOT_FOUND
        raise NotImplementedError

