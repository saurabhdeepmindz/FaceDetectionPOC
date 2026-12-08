"""
@file     tests/security/test_no_live_data_in_test_env.py
@module   Access control
@description
  Environments start from one release and hold no live data.
  In plain words: Environments start from one release and hold no live data. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_no_live_data_in_test_env.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-013
@subtask  ST-API09-013-IN-05
"""

class TestNoLiveDataInTestEnv:
    """
    @class TestNoLiveDataInTestEnv
    @story US-API09-013
    @subtask ST-API09-013-IN-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_live_keys_or_tenants(self):
        """
        @tc TC-API09-013-S01
        @story US-API09-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

