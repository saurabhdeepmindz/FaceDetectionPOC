"""
@file     apps/admin_api/schemas/tenants/test_create_tenant_schema.py
@module   Tenant administration
@description
  Tests of CreateTenantSchema.
  In plain words: good body, every wrong field named, region rule, hostile text kept plain.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-02
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.tenants.create_tenant_schema import CreateTenantSchema

GOOD = dict(name="Alpha Industries", short_code="ABCIND", primary_contact="R. Menon", delivery_type="cloud_hosted", region="ap-south-1",
            requests_per_minute=60, monthly_allowance=300000, admin_name="R. Menon", admin_email="r.menon@alpha.example")


def fields(body) -> set[str]:
    try:
        CreateTenantSchema(**body)
    except ValidationError as error:
        return {str(e["loc"][0]) for e in error.errors()}
    return set()


class TestCreateTenantSchema:
    def test_a_good_body_is_accepted(self):
        """@tc TC-PLT01-002-J01"""
        assert CreateTenantSchema(**GOOD).short_code == "ABCIND"

    def test_all_wrong_fields_are_named_together(self):
        """@tc TC-PLT01-002-S02"""
        bad = {**GOOD, "name": "", "short_code": "a b", "requests_per_minute": 0, "monthly_allowance": -1, "admin_email": "nope", "primary_contact": "x" * 201}
        assert fields(bad) == {"name", "short_code", "requests_per_minute", "monthly_allowance", "admin_email", "primary_contact"}

    @pytest.mark.parametrize("code", ["", "a", "a" * 9, "AB-C", "AB C", "AB\u00c9"])
    def test_short_code_rule(self, code):
        """@tc TC-PLT01-002-S02"""
        assert fields({**GOOD, "short_code": code}) == {"short_code"}

    def test_eight_characters_are_the_longest_short_code(self):
        """@tc TC-PLT01-002-S02"""
        assert CreateTenantSchema(**{**GOOD, "short_code": "ABCDEFGH"}).short_code == "ABCDEFGH"

    def test_region_rule(self):
        """@tc TC-PLT01-002-E01"""
        assert fields({**GOOD, "region": None}) == {"region"}
        assert fields({**GOOD, "region": "mars-1"}) == {"region"}
        assert fields({**GOOD, "delivery_type": "on_premise", "region": None}) == set()
        assert fields({**GOOD, "delivery_type": "on_premise"}) == {"region"}

    def test_limits_are_whole_numbers_in_range(self):
        """@tc TC-PLT01-002-E02"""
        for field in ("requests_per_minute", "monthly_allowance"):
            for v in (True, "60", 60.5, 10**12, 0):
                assert fields({**GOOD, field: v}) == {field}

    def test_a_line_break_in_the_email_or_a_name_is_refused(self):
        """@tc TC-PLT01-002-S03"""
        assert fields({**GOOD, "admin_email": "a@b.example\r\nBcc: x@y.example"}) == {"admin_email"}
        assert fields({**GOOD, "name": "Alpha\nIndustries"}) == {"name"}

    def test_hostile_text_is_kept_as_plain_text(self):
        """@tc TC-PLT01-002-S04"""
        body = CreateTenantSchema(**{**GOOD, "name": "<script>alert(1)</script>'; DROP TABLE tenants;--"})
        assert body.name == "<script>alert(1)</script>'; DROP TABLE tenants;--"

    def test_an_unknown_field_is_refused_and_the_delivery_type_is_checked(self):
        """@tc TC-PLT01-002-S02"""
        assert fields({**GOOD, "tenant_id": "x"}) == {"tenant_id"}
        assert fields({**GOOD, "delivery_type": "satellite"}) == {"delivery_type"}
