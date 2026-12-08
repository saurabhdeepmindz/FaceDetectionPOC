"""
@file     libs/deployment/policies/test_environment_policy.py
@module   Access control
@description
  Environments start from one release and hold no live data.
  In plain words: Environments start from one release and hold no live data. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/deployment/policies/test_environment_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-013
@subtask  ST-API09-013-IN-02
"""

class TestEnvironmentPolicy:
    """
    @class TestEnvironmentPolicy
    @story US-API09-013
    @subtask ST-API09-013-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_live_key_refused_in_staging(self):
        """
        @tc -
        @story US-API09-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_synthetic_data_allowed(self):
        """
        @tc -
        @story US-API09-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

