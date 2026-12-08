"""
@file     libs/common/policies/test_rejection_reply_policy.py
@module   Device API: live person
@description
  Tests of the refusal reply policy.
  In plain words: every Annex D.5 code has a text; no number or model name is in any text.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/common/policies/test_rejection_reply_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-05
"""

import re

from libs.common import RejectionReplyPolicy

SPOOF_CODES = ["STATIC_REPLAY_DETECTED", "SPOOF_DETECTED_PASSIVE_PAD", "SPOOF_DETECTED_MULTI_FRAME_PAD", "PLANAR_MOTION_SPOOF_DETECTED",
               "BORDERLINE_LOW_MOTION_SPOOF", "SCREEN_GLARE_SPOOF_SUSPECTED", "IR_NO_LIVE_FACE", "IR_FLAT_SURFACE_SPOOF"]


class TestRejectionReplyPolicy:
    """
    @class TestRejectionReplyPolicy
    @story US-API03-003
    @subtask ST-API03-003-BE-05
    In plain words: the tests of the refusal reply policy.
    """

    def test_known_codes_have_text_and_unknown_gets_the_generic_one(self):
        """
        @tc TC-API03-003-J02
        @story US-API03-003
        """
        policy = RejectionReplyPolicy()
        assert policy.reply_for("TOO_BLURRY").hint == "Retake the photo." and policy.known("NO_FACE")
        other = policy.reply_for("SOMETHING_NEW")
        assert (other.code, other.message) == ("SOMETHING_NEW", "The check could not be completed.") and not policy.known("SOMETHING_NEW")

    def test_spoof_texts_hide_numbers_models_and_rules(self):
        """
        @tc TC-API03-003-S01
        @story US-API03-003
        @owasp A05 AC-SEC-API-03-17
        """
        policy = RejectionReplyPolicy()
        for code in SPOOF_CODES:
            text = (policy.reply_for(code).message + " " + policy.reply_for(code).hint).lower()
            assert not re.search(r"\d", text) and not any(w in text for w in ("threshold", "model", "score", "rule", "glare", "rigid"))
