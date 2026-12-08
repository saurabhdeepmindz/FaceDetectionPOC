"""
@file     tests/security/test_delete_face_security.py
@module   Access control
@description
  Delete an employee's face data from a device call.
  In plain words: Delete an employee's face data from a device call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/test_delete_face_security.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-001
@subtask  ST-API07-001-BE-08
@contract C-API07-01
"""

class TestDeleteFaceSecurity:
    """
    @class TestDeleteFaceSecurity
    @story US-API07-001
    @subtask ST-API07-001-BE-08
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_no_wrong_revoked_key_refused(self):
        """
        @tc TC-API07-001-S01
        @story US-API07-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_other_tenant_id_not_found(self):
        """
        @tc TC-API07-001-S02
        @story US-API07-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_bad_id_refused_naming_field(self):
        """
        @tc TC-API07-001-S03
        @story US-API07-001
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

