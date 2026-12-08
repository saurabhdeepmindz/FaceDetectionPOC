"""
@file     config/test_loader.py
@module   Access control
@description
  Thresholds and limits come from settings and bad values stop the start.
  In plain words: Thresholds and limits come from settings and bad values stop the start. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/test_loader.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-012
@subtask  ST-API08-012-BE-05
@contract C-API08-05
"""

class TestSettingsLoader:
    """
    @class TestSettingsLoader
    @story US-API08-012
    @subtask ST-API08-012-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_bad_value_names_the_setting(self):
        """
        @tc TC-API08-012-J01
        @story US-API08-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_valid_values_load(self):
        """
        @tc TC-API08-012-J02
        @story US-API08-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

