"""
@file     tests/security/unfiltered_query_util.py
@module   Input handling
@description
  UnfilteredQuery run. Runs a query written without the tenant filter; to prove the second lock.
  In plain words: UnfilteredQuery run. Runs a query written without the tenant filter; to prove the second lock. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/unfiltered_query_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-002
@subtask  ST-API08-002-BE-02
"""

class UnfilteredQuery:
    """
    @class UnfilteredQuery
    @story US-API08-002
    @subtask ST-API08-002-BE-02
    In plain words: part of UnfilteredQuery run. Runs a query written without the tenant filter; to prove the second lock.
    @dependencies none
    Class RTM: US-API08-002 | ST-API08-002-BE-02 | no contract
    """

    def run(self):
        """
        @method UnfilteredQuery.run
        @story US-API08-002
        """
        # TODO: steps of UnfilteredQuery.run as the LLD slice describes them
        raise NotImplementedError

class TestUnfilteredQueryUtil:
    """
    @class TestUnfilteredQueryUtil
    @story US-API08-002
    @subtask ST-API08-002-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api08_002_s01(self):
        """
        @tc TC-API08-002-S01
        @story US-API08-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api08_002_s02(self):
        """
        @tc TC-API08-002-S02
        @story US-API08-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

