"""
@file     apps/admin_api/schemas/auth/test_login_request_schema.py
@module   Access control
@description  Tests of LoginRequestSchema.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-02
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.login_request_schema import LoginRequestSchema


def fields(exc: ValidationError) -> set:
    return {e["loc"][0] for e in exc.errors()}


class TestLoginRequestSchema:
    def test_a_normal_pair_is_accepted(self):
        """@tc TC-LGN01-001-S03"""
        assert LoginRequestSchema(username="asha", password="correct horse").username == "asha"

    def test_markup_and_quotes_stay_plain_text(self):
        """@tc TC-LGN01-001-S03"""
        m = LoginRequestSchema(username="<b>x</b>' OR '1'='1", password="p\"w<script>")
        assert m.username == "<b>x</b>' OR '1'='1" and m.password == 'p"w<script>'

    @pytest.mark.parametrize("data,field", [({"username": 5, "password": "x"}, "username"), ({"username": "a", "password": ["x"]}, "password"),
                                            ({"username": "", "password": "x"}, "username"), ({"username": "a" * 255, "password": "x"}, "username"),
                                            ({"username": "a", "password": ""}, "password"), ({"username": "a", "password": "p" * 257}, "password")])
    def test_wrong_type_or_length_names_the_field(self, data, field):
        """@tc TC-LGN01-001-S03"""
        with pytest.raises(ValidationError) as e:
            LoginRequestSchema(**data)
        assert field in fields(e.value)

    def test_an_extra_field_is_refused_and_the_password_is_not_trimmed(self):
        """@tc TC-LGN01-001-S03"""
        with pytest.raises(ValidationError):
            LoginRequestSchema(username="a", password="x", role="admin")
        assert LoginRequestSchema(username="a", password=" x ").password == " x "
