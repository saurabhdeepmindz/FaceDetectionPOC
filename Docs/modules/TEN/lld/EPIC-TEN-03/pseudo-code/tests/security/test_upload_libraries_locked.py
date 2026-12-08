"""
@file     tests/security/test_upload_libraries_locked.py
@module   Platform security
@description
  UploadLibraryLockCheck verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan).
  In plain words: UploadLibraryLockCheck verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/tests/security/test_upload_libraries_locked.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-010
@subtask  ST-TEN03-010-IN-01
"""

class UploadLibraryLockCheck:
    """
    @class UploadLibraryLockCheck
    @story US-TEN03-010
    @subtask ST-TEN03-010-IN-01
    @owasp A06 AC-SEC-TEN-10-12
    In plain words: part of UploadLibraryLockCheck verify_pinned (picture and list reading libraries are in the lock file and covered by the shared scan).
    @dependencies none
    Class RTM: US-TEN03-010 | ST-TEN03-010-IN-01 | no contract | A06 AC-SEC-TEN-10-12
    """

    def run(self):
        """
        @method UploadLibraryLockCheck.run
        @story US-TEN03-010
        """
        # TODO: The picture and list reading libraries are pinned in the lock file and covered by the shared scan; build stops on critical or high findings with a fix
        raise NotImplementedError

class TestUploadLibrariesLocked:
    """
    @class TestUploadLibrariesLocked
    @story US-TEN03-010
    @subtask ST-TEN03-010-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_placeholder(self):
        """
        @tc -
        @story US-TEN03-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

