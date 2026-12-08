"""
@file     apps/recognition_api/schemas/recognition/test_identify_request_schema.py
@module   Device API: recognition
@description
  Tests of the identify request.
  In plain words: top_k is 1 to 10; bad fields are named.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/test_identify_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-010
@subtask  ST-API02-010-BE-02
"""

import pytest

from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest
from libs.common import InvalidRequestException

GOOD = {"group_id": "site-1", "frames": ["QUJD", "REVG"]}


class TestIdentifyRequest:
    """
    @class TestIdentifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-02
    In plain words: the tests of the identify request.
    """

    def test_top_k_1_to_10(self):
        """
        @tc TC-API02-010-J02
        @story US-API02-010
        """
        assert IdentifyRequest.from_body({**GOOD, "top_k": 10}).to_command("t", "k").top_k == 10
        assert IdentifyRequest.from_body(GOOD).to_command("t", "k").top_k is None
        for bad in (0, 11, "3", 2.5, True):
            with pytest.raises(InvalidRequestException) as seen:
                IdentifyRequest.from_body({**GOOD, "top_k": bad})
            assert "top_k" in [i["field"] for i in seen.value.issues], bad

    def test_other_bad_fields_named(self):
        """
        @tc TC-API02-010-P02
        @story US-API02-010
        """
        for change, field in [({"group_id": "a b"}, "group_id"), ({"threshold": 2}, "threshold"), ({"tenant_id": "x"}, "tenant_id")]:
            with pytest.raises(InvalidRequestException) as seen:
                IdentifyRequest.from_body({**GOOD, **change})
            assert field in [i["field"] for i in seen.value.issues], change
