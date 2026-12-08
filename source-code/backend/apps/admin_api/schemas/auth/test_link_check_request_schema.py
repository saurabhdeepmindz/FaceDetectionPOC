"""
@file     apps/admin_api/schemas/auth/test_link_check_request_schema.py
@module   Session and credentials
@description
  Tests of LinkCheckRequestSchema.
  In plain words: good token, wrong forms, extra fields.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-02
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.link_check_request_schema import LinkCheckRequestSchema

GOOD = "A" * 43


class TestLinkCheckRequestSchema:
    def test_a_token_of_the_link_form_is_accepted(self):
        """@tc TC-LGN01-007-J01"""
        assert LinkCheckRequestSchema(token=GOOD).token == GOOD
        assert LinkCheckRequestSchema(token="a-_" * 60).token

    @pytest.mark.parametrize("bad", ["", "A" * 42, "A" * 201, "A" * 42 + " ", " " + "A" * 43, "A" * 42 + "\n", "A" * 42 + "=", "A" * 42 + "\u00e9", "A/" * 30])
    def test_a_token_of_another_form_is_refused(self, bad):
        """@tc TC-LGN01-007-P01"""
        with pytest.raises(ValidationError):
            LinkCheckRequestSchema(token=bad)

    def test_a_non_text_token_and_extra_fields_are_refused(self):
        """@tc TC-LGN01-007-P01"""
        for body in ({"token": 123}, {"token": None}, {}, {"token": GOOD, "purpose": "reset"}):
            with pytest.raises(ValidationError):
                LinkCheckRequestSchema(**body)
