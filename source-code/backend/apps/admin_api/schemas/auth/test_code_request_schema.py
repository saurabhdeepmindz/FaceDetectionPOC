"""
@file     apps/admin_api/schemas/auth/test_code_request_schema.py
@module   Access control
@description  Tests of CodeRequestSchema.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-02
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.code_request_schema import CodeRequestSchema


class TestCodeRequestSchema:
    def test_six_digits_are_accepted_with_or_without_return_to(self):
        """@tc TC-LGN01-002-S05"""
        assert CodeRequestSchema(code="012345").return_to is None
        assert CodeRequestSchema(code="012345", return_to="/employees").return_to == "/employees"

    @pytest.mark.parametrize("bad", ["12345", "1234567", "12345a", "١٢٣٤٥٦", "12 456", "", 123456, None])
    def test_anything_but_six_ascii_digits_is_refused(self, bad):
        """@tc TC-LGN01-002-S05"""
        with pytest.raises(ValidationError) as e:
            CodeRequestSchema(code=bad)
        assert e.value.errors()[0]["loc"][0] == "code"

    def test_return_to_longer_than_200_is_refused_and_extra_fields_too(self):
        """@tc TC-LGN01-002-S05"""
        with pytest.raises(ValidationError):
            CodeRequestSchema(code="123456", return_to="/" + "a" * 200)
        with pytest.raises(ValidationError):
            CodeRequestSchema(code="123456", role="admin")
