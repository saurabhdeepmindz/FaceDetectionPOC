"""
@file     apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py
@module   Configuration and delivery
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Built and green.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/test_recognition_request_schemas.py
@lld-synced v0.1
@status   built
@story    US-API02-010
@subtask  ST-API02-010-BE-03
"""

import pytest

from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest
from apps.recognition_api.schemas.recognition.verify_request_schema import VerifyRequest
from libs.common import InvalidRequestException

VERIFY = {"external_user_id": "E-1", "group_id": "site-1", "frames": ["QUJD", "REVG"]}
IDENTIFY = {"group_id": "site-1", "frames": ["QUJD", "REVG"]}


def fields_of(schema, body):
    with pytest.raises(InvalidRequestException) as seen:
        schema.from_body(body)
    return [i["field"] for i in seen.value.issues]


class TestRecognitionRequests:
    """
    @class TestRecognitionRequests
    @story US-API02-010
    @subtask ST-API02-010-BE-03
    In plain words: both requests refuse a wrong number of results, a threshold out of range and any field they do not know.
    """

    def test_top_k_1_to_10(self):
        """
        @tc TC-API02-010-S01
        @story US-API02-010
        """
        for good in (1, 10):
            assert IdentifyRequest.from_body({**IDENTIFY, "top_k": good}).to_command("t", "k").top_k == good
        for bad in (0, 11, -1, "3", 2.5, True):
            assert "top_k" in fields_of(IdentifyRequest, {**IDENTIFY, "top_k": bad}), bad
        assert "top_k" in fields_of(VerifyRequest, {**VERIFY, "top_k": 3})  # verify has no result count

    def test_threshold_range(self):
        """
        @tc TC-API02-010-S02
        @story US-API02-010
        """
        for schema, body in ((VerifyRequest, VERIFY), (IdentifyRequest, IDENTIFY)):
            for good in (0, 0.0, 0.42, 1):
                schema.from_body({**body, "threshold": good})
            for bad in (-0.01, 1.01, 2, "0.5", float("nan"), float("inf"), True):
                assert "threshold" in fields_of(schema, {**body, "threshold": bad}), (schema.__name__, bad)

    def test_unknown_field_refused(self):
        """
        @tc TC-API02-010-S03
        @story US-API02-010
        """
        for schema, body in ((VerifyRequest, VERIFY), (IdentifyRequest, IDENTIFY)):
            for extra in ("tenant_id", "is_admin", "admin", "x"):
                assert extra in fields_of(schema, {**body, extra: "1"}), (schema.__name__, extra)
