"""
@file     apps/admin_api/presenters/tenants/test_tenant_presenter.py
@module   Tenant administration
@description
  Tests of TenantPresenter.
  In plain words: listed fields only, masked e-mail, no secret.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-05
"""
import uuid
from types import SimpleNamespace

from apps.admin_api.presenters.tenants.tenant_presenter import TenantPresenter, mask_email


def tenant(**more):
    base = dict(id=uuid.uuid4(), display_no=7, name="Alpha Industries", short_code="ABCIND", status="active", delivery_type="cloud_hosted",
                region="ap-south-1", primary_contact="R. Menon", created_at="2026-12-07T10:00:00Z", password_hash="SECRET", sandbox=True)
    base.update(more)
    return SimpleNamespace(**base)


class TestTenantPresenter:
    def test_list_item_has_the_listed_fields_only(self):
        """@tc TC-PLT01-001-J01"""
        row = TenantPresenter().present_list_item(tenant())
        assert set(row) == {"id", "display_no", "name", "short_code", "status", "delivery_type", "region", "primary_contact", "created_at"}
        assert isinstance(row["id"], str) and "password_hash" not in row and "sandbox" not in row

    def test_a_missing_field_is_left_out_not_invented(self):
        """@tc TC-PLT01-001-P01"""
        row = TenantPresenter().present_list_item(SimpleNamespace(id=uuid.uuid4(), name="x"))
        assert set(row) == {"id", "name"}

    def test_created_masks_the_email_and_names_the_invitation(self):
        """@tc TC-PLT01-002-S06"""
        out = TenantPresenter().present_created(tenant(), {"requests_per_minute": 60, "monthly_allowance": 300000, "x": 1},
                                                {"name": "R. Menon", "email": "r.menon@alpha.example", "password": "p"}, False)
        assert out["first_admin"] == {"name": "R. Menon", "email": "r***@alpha.example"}
        assert out["limits"] == {"requests_per_minute": 60, "monthly_allowance": 300000} and out["invitation_sent"] is False
        text = repr(out)
        assert "r.menon@alpha" not in text and "password" not in text and "SECRET" not in text

    def test_mask_email_gives_nothing_for_a_non_address(self):
        """@tc TC-PLT01-002-S06"""
        for bad in (None, 5, "", "plain", "a@b@c", "@x.example", "x@"):
            assert mask_email(bad) == ""


class TestTenantPresenterDates:
    def test_a_date_goes_out_as_text(self):
        """@tc TC-PLT01-002-J03"""
        from datetime import UTC, datetime
        row = TenantPresenter().present_list_item(tenant(created_at=datetime(2026, 12, 7, 10, 0, tzinfo=UTC)))
        assert row["created_at"] == "2026-12-07T10:00:00+00:00"
