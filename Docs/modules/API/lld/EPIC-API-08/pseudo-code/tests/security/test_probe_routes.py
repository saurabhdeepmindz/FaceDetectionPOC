"""
@file     tests/security/test_probe_routes.py
@module   Access control
@description
  Health and metrics calls.
  In plain words: Health and metrics calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_probe_routes.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-09
@contract C-API08-01, C-API08-02, C-API08-03
"""

class TestProbeRoutes:
    """
    @class TestProbeRoutes
    @story US-API08-001
    @subtask ST-API08-001-BE-09
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_metrics_refused_outside_platform_network(self):
        """
        @tc TC-API08-001-S01
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_live_and_ready_return_status_only(self):
        """
        @tc TC-API08-001-S02
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_failure_body_is_standard_without_stack_or_setting(self):
        """
        @tc TC-API08-001-S01
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

