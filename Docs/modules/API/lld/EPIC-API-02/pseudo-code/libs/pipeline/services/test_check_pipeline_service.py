"""
@file     libs/pipeline/services/test_check_pipeline_service.py
@module   Session and credentials
@description
  Integrator developer gets presence and live-person checks before any comparison.
  In plain words: Integrator developer gets presence and live-person checks before any comparison. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/pipeline/services/test_check_pipeline_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-002
@subtask  ST-API02-002-BE-03
"""

class TestCheckPipeline:
    """
    @class TestCheckPipeline
    @story US-API02-002
    @subtask ST-API02-002-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_gate_then_live_then_compare(self):
        """
        @tc TC-API02-002-J01
        @story US-API02-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_refusal_stops_before_compare(self):
        """
        @tc TC-API02-002-J02
        @story US-API02-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_check_off_is_marked_not_run(self):
        """
        @tc TC-API02-002-J03
        @story US-API02-002
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

