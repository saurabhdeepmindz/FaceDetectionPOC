"""
@file     apps/recognition_api/schemas/recognition/test_verify_request_schema.py
@module   Device API: recognition
@description
  Tests of the verify request.
  In plain words: bad fields are named; the tenant comes from the key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/test_verify_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-010
@subtask  ST-API02-010-BE-01
"""

import pytest

from apps.recognition_api.schemas.recognition.verify_request_schema import VerifyRequest
from libs.common import InvalidRequestException

GOOD = {"external_user_id": "E-100", "group_id": "site-1", "frames": ["QUJD", "REVG"]}


class TestVerifyRequest:
    """
    @class TestVerifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-01
    In plain words: the tests of the verify request.
    """

    def test_good_request_builds_the_command(self):
        """
        @tc TC-API02-010-J01
        @story US-API02-010
        """
        command = VerifyRequest.from_body({**GOOD, "threshold": 0.7}).to_command("t1", "k1")
        assert (command.tenant_id, command.key_id, command.threshold, command.photos) == ("t1", "k1", 0.7, ("QUJD", "REVG"))

    def test_bad_fields_are_named(self):
        """
        @tc TC-API02-010-P01
        @story US-API02-010
        """
        for change, field in [({"external_user_id": "a b"}, "external_user_id"), ({"group_id": ""}, "group_id"), ({"threshold": 1.5}, "threshold"),
                              ({"threshold": "0.5"}, "threshold"), ({"tenant_id": "x"}, "tenant_id"), ({"threshold": float("nan")}, "threshold")]:
            with pytest.raises(InvalidRequestException) as seen:
                VerifyRequest.from_body({**GOOD, **change})
            assert field in [i["field"] for i in seen.value.issues], change
