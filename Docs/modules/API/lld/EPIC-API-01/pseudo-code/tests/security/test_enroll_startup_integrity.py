"""
@file     tests/security/test_enroll_startup_integrity.py
@module   Configuration and delivery
@description
  Security reviewer sees the service refuse to start with a tampered model or a risky dependency.
  In plain words: Security reviewer sees the service refuse to start with a tampered model or a risky dependency. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/test_enroll_startup_integrity.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-011
@subtask  ST-API01-011-BE-02
"""

class TestStartupIntegrity:
    """
    @class TestStartupIntegrity
    @story US-API01-011
    @subtask ST-API01-011-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tampered_model_not_ready(self):
        """
        @tc TC-API01-011-S01
        @story US-API01-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

