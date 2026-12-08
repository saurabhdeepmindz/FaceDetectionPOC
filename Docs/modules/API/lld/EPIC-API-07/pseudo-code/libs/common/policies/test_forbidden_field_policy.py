"""
@file     libs/common/policies/test_forbidden_field_policy.py
@module   Front-end shared pieces
@description
  No call returns a template or a secret.
  In plain words: No call returns a template or a secret. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/common/policies/test_forbidden_field_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-008
@subtask  ST-API07-008-BE-02
"""

class TestForbiddenFieldPolicy:
    """
    @class TestForbiddenFieldPolicy
    @story US-API07-008
    @subtask ST-API07-008-BE-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_dirty_schema_fails(self):
        """
        @tc TC-API07-008-J01
        @story US-API07-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_clean_schema_passes(self):
        """
        @tc TC-API07-008-J01
        @story US-API07-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

