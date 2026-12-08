"""
@file     apps/recognition_api/middleware/test_enroll_limits.py
@module   Audit and logging
@description
  Integrator developer is protected by size, image-type and rate limits.
  In plain words: Integrator developer is protected by size, image-type and rate limits. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/middleware/test_enroll_limits.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-008
@subtask  ST-API01-008-BE-01
"""

class TestEnrollLimits:
    """
    @class TestEnrollLimits
    @story US-API01-008
    @subtask ST-API01-008-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_oversize_413_before_read(self):
        """
        @tc TC-API01-008-J01
        @story US-API01-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

