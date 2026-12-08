"""
@file     tests/security/helpers/schema_negative_case_helper.py
@module   Input handling
@description
  builds wrong type, length, format, range cases.
  In plain words: builds wrong type, length, format, range cases. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/schema_negative_case_helper.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-07
"""

class SchemaNegativeCaseHelper:
    """
    @class SchemaNegativeCaseHelper
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-07
    In plain words: builds wrong type, length, format, range cases.
    @dependencies none
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-07 | no contract
    """

    def cases_for(self, openapi_schema):
        """
        @method SchemaNegativeCaseHelper.cases_for
        @story US-SEC01-005
        """
        # TODO: steps of SchemaNegativeCaseHelper.cases_for as the LLD slice describes them
        raise NotImplementedError

class TestInputValidation:
    """
    @class TestInputValidation
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_005_s01(self):
        """
        @tc TC-SEC01-005-S01
        @story US-SEC01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_sec01_005_s02(self):
        """
        @tc TC-SEC01-005-S02
        @story US-SEC01-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

