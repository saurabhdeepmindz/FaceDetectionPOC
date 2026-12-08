"""
@file     tests/security/test_cache_prefix.py
@module   Session and credentials
@description
  Cache entries and stored objects are tenant-prefixed.
  In plain words: Cache entries and stored objects are tenant-prefixed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_cache_prefix.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-003
@subtask  ST-API08-003-BE-05
@contract C-API08-04
"""

class TestCachePrefix:
    """
    @class TestCachePrefix
    @story US-API08-003
    @subtask ST-API08-003-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_every_cache_key_and_object_path_starts_with_tenant(self):
        """
        @tc TC-API08-003-S01
        @story US-API08-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tenant_a_cannot_read_tenant_b_entry(self):
        """
        @tc TC-API08-003-S01
        @story US-API08-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

