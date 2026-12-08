"""
@file     tests/load/load_profile.py
@module   Access control
@description
  LoadProfile ramp; hold; spike. Stages and values from settings of the run; spike value and pass rule are open.
  In plain words: LoadProfile ramp; hold; spike. Stages and values from settings of the run; spike value and pass rule are open. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/load/load_profile.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-016
@subtask  ST-API09-016-IN-02
"""

class LoadProfile:
    """
    @class LoadProfile
    @story US-API09-016
    @subtask ST-API09-016-IN-02
    In plain words: part of LoadProfile ramp; hold; spike. Stages and values from settings of the run; spike value and pass rule are open.
    @dependencies none
    Class RTM: US-API09-016 | ST-API09-016-IN-02 | no contract
    """

    def run(self):
        """
        @method LoadProfile.run
        @story US-API09-016
        """
        # TODO: steps of LoadProfile.run as the LLD slice describes them
        raise NotImplementedError

class TestLoadProfile:
    """
    @class TestLoadProfile
    @story US-API09-016
    @subtask ST-API09-016-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_016_p03(self):
        """
        @tc TC-API09-016-P03
        @story US-API09-016
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_016_e03(self):
        """
        @tc TC-API09-016-E03
        @story US-API09-016
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

