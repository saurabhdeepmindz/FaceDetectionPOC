"""
@file     tests/api/test_health_metrics_contract.py
@module   Access control
@description
  Health and metrics calls.
  In plain words: Health and metrics calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/api/test_health_metrics_contract.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-10
@contract C-API08-01, C-API08-02, C-API08-03
"""

class TestHealthMetricsContract:
    """
    @class TestHealthMetricsContract
    @story US-API08-001
    @subtask ST-API08-001-BE-10
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_live_always_answers(self):
        """
        @tc TC-API08-001-S01
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_ready_503_when_dependency_down(self):
        """
        @tc TC-API08-001-S02
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_metrics_prometheus_format(self):
        """
        @tc TC-API08-001-S01
        @story US-API08-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

