"""
@file     tests/security/test_transport_encryption.py
@module   Platform security
@description
  Encryption in transit and at rest.
  In plain words: Encryption in transit and at rest. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/test_transport_encryption.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-009
@subtask  ST-API07-009-BE-06
"""

class TestTransportEncryption:
    """
    @class TestTransportEncryption
    @story US-API07-009
    @subtask ST-API07-009-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_plain_http_refused_or_redirected(self):
        """
        @tc TC-API07-009-S01
        @story US-API07-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_old_tls_version_refused(self):
        """
        @tc TC-API07-009-S02
        @story US-API07-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_db_cache_outside_calls_use_secure_transport(self):
        """
        @tc TC-API07-009-S01
        @story US-API07-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

