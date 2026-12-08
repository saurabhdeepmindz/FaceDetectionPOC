"""
@file     tests/security/test_production_profile_deployed.py
@module   Configuration and delivery
@description
  Closed production configuration and encryption settings.
  In plain words: Closed production configuration and encryption settings. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_production_profile_deployed.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-005
@subtask  ST-API08-005-BE-11
"""

class TestProductionProfileDeployed:
    """
    @class TestProductionProfileDeployed
    @story US-API08-005
    @subtask ST-API08-005-BE-11
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_default_credentials_outside_sandbox(self):
        """
        @tc TC-API08-005-S01
        @story US-API08-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_docs_endpoints_off(self):
        """
        @tc TC-API08-005-S02
        @story US-API08-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_container_non_root(self):
        """
        @tc TC-API08-005-S01
        @story US-API08-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_roles_least_privilege(self):
        """
        @tc TC-API08-005-S02
        @story US-API08-005
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

