"""
@file     tests/security/test_settings_only_in_config.py
@module   Access control
@description
  test_no_production_value_in_repository. Backed by the structure checker rule B12 (make lint-structure).
  In plain words: test_no_production_value_in_repository. Backed by the structure checker rule B12 (make lint-structure). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_settings_only_in_config.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-012
@subtask  ST-API08-012-BE-07
@contract C-API08-05
"""

class TestSettingsOnlyInConfig:
    """
    @class TestSettingsOnlyInConfig
    @story US-API08-012
    @subtask ST-API08-012-BE-07
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_environment_read_outside_config(self):
        """
        @tc TC-API08-012-S01
        @story US-API08-012
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

