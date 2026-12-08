"""
@file     tests/security/conftest.py
@module   Security test set
@description
  fake clock fixture; pytest marker.
  In plain words: fake clock fixture; pytest marker. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/conftest.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-028
@subtask  ST-SEC01-028-IN-01
"""

class SecurityTestKit:
    """
    @class SecurityTestKit
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-01
    In plain words: part of fake clock fixture; pytest marker.
    @dependencies none
    Class RTM: US-SEC01-028 | ST-SEC01-028-IN-01 | no contract
    """

    def make_tenant(self):
        """
        @method SecurityTestKit.make_tenant
        @story US-SEC01-028
        """
        # TODO: steps of SecurityTestKit.make_tenant as the LLD slice describes them
        raise NotImplementedError

    def client_as(self, role):
        """
        @method SecurityTestKit.client_as
        @story US-SEC01-028
        """
        # TODO: steps of SecurityTestKit.client_as as the LLD slice describes them
        raise NotImplementedError

    def key_for(self, tenant):
        """
        @method SecurityTestKit.key_for
        @story US-SEC01-028
        """
        # TODO: steps of SecurityTestKit.key_for as the LLD slice describes them
        raise NotImplementedError

class TestConftest:
    """
    @class TestConftest
    @story US-SEC01-028
    @subtask ST-SEC01-028-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_placeholder(self):
        """
        @tc -
        @story US-SEC01-028
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

