"""
@file     apps/recognition_api/dependencies/test_idempotency_dependency.py
@module   Audit and logging
@description
  Integrator developer can retry an enrolment safely.
  In plain words: Integrator developer can retry an enrolment safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/dependencies/test_idempotency_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-006
@subtask  ST-API01-006-BE-02
"""

class TestIdempotency:
    """
    @class TestIdempotency
    @story US-API01-006
    @subtask ST-API01-006-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_repeat_returns_first_result(self):
        """
        @tc TC-API01-006-J01
        @story US-API01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_same_key_other_body_is_400(self):
        """
        @tc TC-API01-006-J01
        @story US-API01-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

