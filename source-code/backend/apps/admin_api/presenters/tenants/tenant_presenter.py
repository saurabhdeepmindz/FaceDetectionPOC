"""
@file     apps/admin_api/presenters/tenants/tenant_presenter.py
@module   Tenant administration
@description
  TenantPresenter.
  In plain words: the list item and the created-tenant answer; the first administrator's e-mail is masked, no password or link is ever shown.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/presenters/tenants/tenant_presenter.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-05
@contract C-PLT01-01
"""
from datetime import datetime
from typing import Any

from apps.admin_api.presenters.base_presenter import BasePresenter

LIST_FIELDS = ("id", "display_no", "name", "short_code", "status", "delivery_type", "region", "primary_contact", "created_at")


def mask_email(address: object) -> str:
    """The first letter and the domain of an e-mail; anything that is not an address gives an empty text."""
    if not isinstance(address, str) or address.count("@") != 1 or address.startswith("@") or address.endswith("@"):
        return ""
    local, domain = address.split("@")
    return f"{local[0]}***@{domain}"


class TenantPresenter(BasePresenter):
    """
    @class TenantPresenter
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-05
    @contract C-PLT01-01
    @owasp A02 AC-SEC-PLT-05-07
    In plain words: `present_list_item` gives the listed fields only; `present_created` adds the first administrator (name and masked e-mail), the starting limits
    and whether the invitation was sent. Nothing that holds a password, a link or a key leaves here.
    @dependencies BasePresenter
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-05 | C-PLT01-01 | A02 AC-SEC-PLT-05-07
    """

    def present_list_item(self, tenant: Any) -> dict:
        """@method TenantPresenter.present_list_item  One row of the tenant list."""
        row = {name: self._read(tenant, name) for name in LIST_FIELDS if self._has(tenant, name)}
        return {key: self._plain(key, value) for key, value in row.items()}

    @staticmethod
    def _plain(key: str, value: Any) -> Any:
        if key == "id":
            return str(value)
        return value.isoformat() if isinstance(value, datetime) else value

    def present_detail(self, tenant: Any, limits: Any) -> dict:
        """@method TenantPresenter.present_detail  One tenant with its two limits (None when it has none)."""
        shown = None if limits is None else {"requests_per_minute": int(limits.requests_per_minute), "monthly_allowance": int(limits.monthly_allowance)}
        kept = {name: self._plain(name, self._read(tenant, name)) for name in ("offboarded_at", "usage_retain_until", "keep_months") if self._has(tenant, name) and self._read(tenant, name) is not None}
        return {**self.present_list_item(tenant), "limits": shown, **kept}

    def present_created(self, tenant: Any, limits: dict, first_admin: dict, invitation_sent: bool) -> dict:
        """@method TenantPresenter.present_created  The 201 answer of the create call."""
        admin = {"name": str(first_admin.get("name", "")), "email": mask_email(first_admin.get("email"))}
        starting = {key: limits[key] for key in ("requests_per_minute", "monthly_allowance") if key in limits}
        return {**self.present_list_item(tenant), "limits": starting, "first_admin": admin, "invitation_sent": bool(invitation_sent)}
