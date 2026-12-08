"""
@file     tests/api/test_key_hash_stored.py
@module   Access control
@description
  API keys are stored as hashes and compared in constant time.
  In plain words: API keys are stored as hashes and compared in constant time. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/api/test_key_hash_stored.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-010
@subtask  ST-API07-010-BE-03
"""

class TestKeyHashStored:
    """
    @class TestKeyHashStored
    @story US-API07-010
    @subtask ST-API07-010-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_created_key_row_is_sha256_hash(self):
        """
        @tc TC-API07-010-P01
        @story US-API07-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

