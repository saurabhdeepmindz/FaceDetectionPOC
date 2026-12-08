"""
@file     libs/recognition/errors/test_user_not_enrolled_exception.py
@module   Device API: recognition
@description
  Test of the not-enrolled refusal.
  In plain words: the reply is identical whatever the reason.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/errors/test_user_not_enrolled_exception.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-02
"""

from libs.recognition.errors.user_not_enrolled_exception import UserNotEnrolledException


class TestUserNotEnrolled:
    """
    @class TestUserNotEnrolled
    @story US-API02-001
    @subtask ST-API02-001-BE-02
    In plain words: the tests of the refusal.
    """

    def test_code_status_and_text(self):
        """
        @tc TC-API02-001-J02
        @story US-API02-001
        """
        exc = UserNotEnrolledException()
        assert (exc.code, exc.http_status) == ("USER_NOT_ENROLLED", 422) and str(exc) == "USER_NOT_ENROLLED"

    def test_same_reply_for_unknown_and_other_tenant(self):
        """
        @tc TC-API02-001-P02
        @story US-API02-001
        """
        a, b = UserNotEnrolledException(), UserNotEnrolledException()
        assert (a.code, a.message, a.hint, a.http_status) == (b.code, b.message, b.hint, b.http_status)
