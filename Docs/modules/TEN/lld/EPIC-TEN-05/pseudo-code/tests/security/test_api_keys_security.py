"""
@file     tests/security/test_api_keys_security.py
@module   Error handling
@description
  Security test pack for API keys.
  In plain words: Security test pack for API keys. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/tests/security/test_api_keys_security.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-014
@subtask  ST-TEN05-014-IN-02
@contract C-TEN05-01
"""

class TestApiKeysSecurity:
    """
    @class TestApiKeysSecurity
    @story US-TEN05-014
    @subtask ST-TEN05-014-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_cross_tenant(self):
        """
        @tc TC-TEN05-014-S01
        @story US-TEN05-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_hash_only(self):
        """
        @tc TC-TEN05-014-S02
        @story US-TEN05-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_secret_not_in_logs(self):
        """
        @tc TC-TEN05-014-S03
        @story US-TEN05-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_refusal_alert(self):
        """
        @tc TC-TEN05-014-S04
        @story US-TEN05-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

