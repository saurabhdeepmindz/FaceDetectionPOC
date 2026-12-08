"""
@file     tests/security/network_block_util.py
@module   Configuration and delivery
@description
  NetworkBlock deny_outbound; attempts. Fails the test when the process opens a socket to an outside address.
  In plain words: NetworkBlock deny_outbound; attempts. Fails the test when the process opens a socket to an outside address. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/network_block_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-005
@subtask  ST-API07-005-BE-06
"""

class NetworkBlock:
    """
    @class NetworkBlock
    @story US-API07-005
    @subtask ST-API07-005-BE-06
    In plain words: part of NetworkBlock deny_outbound; attempts. Fails the test when the process opens a socket to an outside address.
    @dependencies none
    Class RTM: US-API07-005 | ST-API07-005-BE-06 | no contract
    """

    def run(self):
        """
        @method NetworkBlock.run
        @story US-API07-005
        """
        # TODO: steps of NetworkBlock.run as the LLD slice describes them
        raise NotImplementedError

class TestNetworkBlockUtil:
    """
    @class TestNetworkBlockUtil
    @story US-API07-005
    @subtask ST-API07-005-BE-06
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api07_005_s01(self):
        """
        @tc TC-API07-005-S01
        @story US-API07-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api07_005_s02(self):
        """
        @tc TC-API07-005-S02
        @story US-API07-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api07_005_s03(self):
        """
        @tc TC-API07-005-S03
        @story US-API07-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

