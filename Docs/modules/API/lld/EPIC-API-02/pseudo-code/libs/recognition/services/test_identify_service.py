"""
@file     libs/recognition/services/test_identify_service.py
@module   Input handling
@description
  Integrator developer identifies a person in one group.
  In plain words: Integrator developer identifies a person in one group. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/test_identify_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-003
@subtask  ST-API02-003-BE-05
@contract C-API02-02
"""

class TestIdentifyService:
    """
    @class TestIdentifyService
    @story US-API02-003
    @subtask ST-API02-003-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_matched_above_threshold(self):
        """
        @tc TC-API02-003-J01
        @story US-API02-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_not_matched_best_score(self):
        """
        @tc TC-API02-003-J02
        @story US-API02-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_top_k_range(self):
        """
        @tc TC-API02-003-J03
        @story US-API02-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_other_group_never_returned(self):
        """
        @tc TC-API02-003-J04
        @story US-API02-003
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

