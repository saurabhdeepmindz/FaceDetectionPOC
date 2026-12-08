"""
@file     tests/e2e/test_delete_end_to_end.py
@module   Access control
@description
  Check the deletion end to end with the Employee List and the audit log.
  In plain words: Check the deletion end to end with the Employee List and the audit log. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/e2e/test_delete_end_to_end.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-011
@subtask  ST-API07-011-IN-01
@contract C-API07-01, C-API07-02
"""

class TestDeleteEndToEnd:
    """
    @class TestDeleteEndToEnd
    @story US-API07-011
    @subtask ST-API07-011-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_delete_both_ways_then_verify_and_identify(self):
        """
        @tc TC-API07-011-E01
        @story US-API07-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_audit_entry_has_no_template_or_photo(self):
        """
        @tc TC-API07-011-E01
        @story US-API07-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_deactivated_employee_is_not_a_deletion(self):
        """
        @tc TC-API07-011-E01
        @story US-API07-011
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

