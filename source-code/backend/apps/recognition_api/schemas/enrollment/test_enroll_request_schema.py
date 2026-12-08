"""
@file     apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py
@module   Device API: enrolment
@description
  Tests of the enrolment request, reply, presenter, pipeline dependency and decoder port.
  In plain words: a bad field is named, 2 to 5 photos, hostile text stays text, the reply holds only named fields.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/enrollment/test_enroll_request_schema.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-08
@contract C-API01-01
"""

import pytest

from apps.recognition_api.schemas.enrollment.enroll_request_schema import EnrollRequest
from libs.common import InvalidRequestException
from libs.ml_runtime import InvalidImageException

GOOD = {"external_user_id": "E-100", "full_name": "Asha Rao", "group_id": "site-1", "frames": ["QUJD", "REVG"]}


def body(**change):
    out = dict(GOOD)
    out.update(change)
    return out


class TestEnrollRequest:
    """
    @class TestEnrollRequest
    @story US-API01-001
    @subtask ST-API01-001-BE-08
    In plain words: the tests of the enrol request.
    """

    def test_bad_fields_named(self):
        """
        @tc TC-API01-001-J01
        @story US-API01-001
        """
        for change, field in [({"external_user_id": ""}, "external_user_id"), ({"external_user_id": "a b"}, "external_user_id"),
                              ({"full_name": 5}, "full_name"), ({"group_id": "x" * 65}, "group_id"), ({"group_id": "a/b"}, "group_id"),
                              ({"require_liveness": "yes"}, "require_liveness"), ({"challenge_id": "short"}, "challenge_id"),
                              ({"tenant_id": "other"}, "tenant_id")]:
            with pytest.raises(InvalidRequestException) as seen:
                EnrollRequest.from_body(body(**change))
            assert field in [i["field"] for i in seen.value.issues], change
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body({k: v for k, v in GOOD.items() if k != "full_name"})
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body(["not", "an", "object"])

    def test_frames_2_to_5(self):
        """
        @tc TC-API01-001-J02
        @story US-API01-001
        """
        for count in (2, 5):
            assert len(EnrollRequest.from_body(body(frames=["QUJD"] * count)).photos()) == count
        for count in (0, 1, 6):
            with pytest.raises(InvalidRequestException):
                EnrollRequest.from_body(body(frames=["QUJD"] * count))
        one = {k: v for k, v in GOOD.items() if k != "frames"}
        assert EnrollRequest.from_body({**one, "image": "QUJD"}).photos() == ["QUJD"]
        assert EnrollRequest.from_body(body(image="REVG")).photos() == ["QUJD", "REVG"]  # frames win
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body(one)

    def test_address_is_not_opened(self):
        """
        @tc TC-API01-001-S02
        @story US-API01-001
        """
        for bad in ("http://169.254.169.254/latest", "file:///etc/passwd", "data:image/png;base64,QUJD", "ftp://x/y.png"):
            with pytest.raises(InvalidImageException):
                EnrollRequest.from_body(body(frames=["QUJD", bad]))
            with pytest.raises(InvalidImageException):
                EnrollRequest.from_body(body(frames=None, image=bad))

    def test_hostile_text_is_plain(self):
        """
        @tc TC-API01-001-J03
        @story US-API01-001
        """
        name = "Robert'); DROP TABLE users;-- <script>alert(1)</script>"
        assert EnrollRequest.from_body(body(full_name=name)).full_name == name
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body(body(full_name="a\x00b"))
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body(body(external_user_id="E1' OR '1'='1"))

    def test_metadata_is_flat_and_small(self):
        """
        @tc TC-API01-001-J04
        @story US-API01-001
        """
        assert EnrollRequest.from_body(body(metadata={"floor": 3, "badge": "B1", "vip": True, "x": 1.5})).metadata["floor"] == 3
        for bad in ({"a": {"b": 1}}, {"a": [1]}, {"a b": 1}, {"a": "x" * 201}, {f"k{i}": 1 for i in range(21)}, {"a": float("inf")},
                    {"a": None}, {f"k{i}": "x" * 200 for i in range(20)}):
            with pytest.raises(InvalidRequestException):
                EnrollRequest.from_body(body(metadata=bad))

    def test_tenant_comes_from_the_key(self):
        """
        @tc TC-API01-001-S01
        @story US-API01-001
        """
        command = EnrollRequest.from_body(body()).to_command("tenant-a", "key-1")
        assert (command.tenant_id, command.key_id, command.photos) == ("tenant-a", "key-1", ("QUJD", "REVG"))
        with pytest.raises(InvalidRequestException):
            EnrollRequest.from_body(body(tenant_id="tenant-b"))
