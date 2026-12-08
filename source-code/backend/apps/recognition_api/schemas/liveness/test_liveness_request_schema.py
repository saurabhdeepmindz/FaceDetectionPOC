"""
@file     apps/recognition_api/schemas/liveness/test_liveness_request_schema.py
@module   Device API: live person
@description
  Tests of the liveness request.
  In plain words: frames 2 to 5, one image, web addresses and unknown fields refused, no tenant in the body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/test_liveness_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API03-010
@subtask  ST-API03-010-BE-02
@contract C-API03-01
"""

import pytest

from apps.recognition_api.schemas.liveness.liveness_request_schema import LivenessRequest
from libs.common import InvalidRequestException
from libs.ml_runtime import InvalidImageException

PIC = "QUJD"


def load(body):
    return LivenessRequest.from_body(body)


class TestLivenessRequest:
    """
    @class TestLivenessRequest
    @story US-API03-010
    @subtask ST-API03-010-BE-02
    In plain words: the tests of the liveness request.
    """

    def test_a_burst_and_a_single_image_are_accepted(self):
        """
        @tc TC-API03-010-J01
        @story US-API03-010
        """
        cmd = load({"frames": [PIC, PIC], "ir_image": PIC, "challenge_id": "abcdefghijklmnop1234"}).to_command("t1", "fdk_a")
        assert (cmd.tenant_id, cmd.key_id, cmd.photos, cmd.ir_image) == ("t1", "fdk_a", (PIC, PIC), PIC)
        assert load({"image": PIC}).to_command("t1", "k").photos == (PIC,)

    @pytest.mark.parametrize("body", [{"frames": [PIC]}, {"frames": [PIC] * 6}, {}])
    def test_frame_counts_are_2_to_5(self, body):
        """
        @tc TC-API03-010-S02
        @story US-API03-010
        @owasp A03 AC-SEC-API-03-04
        """
        with pytest.raises(InvalidRequestException):
            load(body)

    def test_a_web_address_is_invalid_image_and_never_fetched(self):
        """
        @tc TC-API03-010-S01
        @story US-API03-010
        @owasp A10 AC-SEC-API-03-06
        """
        for url in ("http://169.254.169.254/latest", "https://example.com/a.jpg", "file:///etc/passwd", "ftp://x/y"):
            with pytest.raises(InvalidImageException) as seen:
                load({"frames": [url, PIC]})
            assert seen.value.code == "INVALID_IMAGE"

    def test_unknown_fields_and_a_tenant_in_the_body_are_refused(self):
        """
        @tc TC-API03-010-S03
        @story US-API03-010
        """
        for extra in ({"tenant_id": "other"}, {"threshold": 0.1}, {"is_live": True}):
            with pytest.raises(InvalidRequestException):
                load({"frames": [PIC, PIC], **extra})
