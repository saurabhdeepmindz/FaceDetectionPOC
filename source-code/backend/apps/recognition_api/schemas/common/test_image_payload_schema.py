"""
@file     apps/recognition_api/schemas/common/test_image_payload_schema.py
@module   Input handling
@description
  Supporting tests of ImagePayloadSchema (no TC id): the image text is plain base64 under a length cap, the name is a safe file name, nothing else is accepted.
  In plain words: a request that carries a picture has a plain base64 text of a bounded size and, if given, a safe file name; the picture itself is checked later by content.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/schemas/common/test_image_payload_schema.py
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-01
"""
import base64

import pytest
from pydantic import ValidationError

from apps.recognition_api.schemas.common.image_payload_schema import MAX_BASE64_CHARS, ImagePayloadSchema
from tests.data.images.make_upload_test_set import UploadTestSetBuilder, png

GOOD = base64.b64encode(png()).decode()


def _bad(**fields):
    with pytest.raises(ValidationError) as caught:
        ImagePayloadSchema(**fields)
    return {".".join(str(p) for p in e["loc"]) for e in caught.value.errors()}


class TestImagePayloadSchema:
    """
    @class TestImagePayloadSchema
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-01
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_a_good_payload_is_accepted_and_decodes_to_the_same_bytes(self):
        """
        @tc -
        @story US-SEC01-008
        """
        payload = ImagePayloadSchema(image_base64=GOOD, declared_name="face.png")
        assert payload.decode() == png() and payload.declared_name == "face.png"
        assert ImagePayloadSchema(image_base64=GOOD).declared_name is None

    def test_the_cap_is_twelve_megabytes_as_base64(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert MAX_BASE64_CHARS == 12 * 1024 * 1024 * 4 // 3
        edge = "A" * MAX_BASE64_CHARS
        assert ImagePayloadSchema(image_base64=edge).image_base64 == edge
        assert "image_base64" in _bad(image_base64=edge + "A" * 4)

    @pytest.mark.parametrize("text", ["", " ", "====", "abc", "ab=c", "AAAA\nAAAA", "AAAA AAAA", "AA#A", "<svg>", "AAAA\x00", "AAAA\u200b", "é" * 4, "AAA=AAAA"])
    def test_text_that_is_not_plain_base64_is_refused(self, text):
        """
        @tc -
        @story US-SEC01-008
        """
        assert "image_base64" in _bad(image_base64=text)

    @pytest.mark.parametrize("value", [None, 5, b"AAAA", ["AAAA"], {"a": "b"}])
    def test_a_value_that_is_not_text_is_refused(self, value):
        """
        @tc -
        @story US-SEC01-008
        """
        assert "image_base64" in _bad(image_base64=value)

    def test_the_image_text_is_required_and_other_fields_are_refused(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert "image_base64" in _bad()
        assert "tenant_id" in _bad(image_base64=GOOD, tenant_id="x")
        assert "is_admin" in _bad(image_base64=GOOD, is_admin=True)

    def test_every_unsafe_declared_name_of_the_upload_test_set_is_refused(self):
        """
        @tc -
        @story US-SEC01-008
        """
        names = [c.declared_name for c in UploadTestSetBuilder().cases() if c.name.startswith("unsafe_name_")]
        assert len(names) >= 10
        for name in names:
            assert "declared_name" in _bad(image_base64=GOOD, declared_name=name), repr(name)

    def test_the_good_names_of_the_upload_test_set_are_accepted(self):
        """
        @tc -
        @story US-SEC01-008
        """
        for case in UploadTestSetBuilder().cases():
            if not case.name.startswith("unsafe_name_"):
                assert ImagePayloadSchema(image_base64=GOOD, declared_name=case.declared_name).declared_name == case.declared_name

    def test_the_long_image_text_is_not_scanned_character_by_character(self, monkeypatch):
        """
        @tc -
        @story US-SEC01-008
        In plain words: the generic text scan is skipped for the picture text (the pattern check covers it), so a 12 MB text costs no seconds.
        """
        import libs.common.models.strict_request_model as base

        calls = []
        real = base.unicodedata.category
        monkeypatch.setattr(base.unicodedata, "category", lambda c: calls.append(c) or real(c))
        ImagePayloadSchema(image_base64="A" * 100_000, declared_name="face.png")
        assert len(calls) < 100

    def test_decode_refuses_a_text_that_is_not_valid_base64(self):
        """
        @tc -
        @story US-SEC01-008
        In plain words: right length and letters but wrong padding is still refused when decoded.
        """
        assert "image_base64" in _bad(image_base64="AAAAA")
