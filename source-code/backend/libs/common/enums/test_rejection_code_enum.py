"""
@file     libs/common/enums/test_rejection_code_enum.py
@module   Platform security
@description
  Tests of the refusal code enum.
  In plain words: every code of the reply policy is a member; from_text is exact.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/common/enums/test_rejection_code_enum.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""

from libs.common import RejectionReplyPolicy
from libs.common.enums.rejection_code_enum import RejectionCode


class TestRejectionCode:
    """
    @class TestRejectionCode
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of the refusal code enum.
    """

    def test_every_member_has_a_text_in_the_reply_policy(self):
        """
        @tc TC-API01-002-J01
        @story US-API01-002
        """
        policy = RejectionReplyPolicy()
        assert all(policy.known(code.value) for code in RejectionCode) and RejectionCode.NO_FACE == "NO_FACE"

    def test_from_text_is_exact(self):
        """
        @tc TC-API01-002-P01
        @story US-API01-002
        """
        assert RejectionCode.from_text("TOO_BLURRY") is RejectionCode.TOO_BLURRY
        for bad in ("too_blurry", " TOO_BLURRY", "TOO_BLURRY ", "", "UNKNOWN_CODE", None, 5, b"NO_FACE"):
            assert RejectionCode.from_text(bad) is None
