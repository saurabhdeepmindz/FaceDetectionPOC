"""
@file     apps/admin_api/composition/__init__.py
@module   Admin API
@description
  Door of the composition folder.
  In plain words: gives the one place where the services are joined to the routers.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-14
"""
from apps.admin_api.composition.auth_composition import AuthComposition
from apps.admin_api.composition.bulk_uploads_composition import BulkUploadsComposition
from apps.admin_api.composition.employees_composition import EmployeesComposition
from apps.admin_api.composition.keys_composition import KeysComposition
from apps.admin_api.composition.mail_composition import MailComposition
from apps.admin_api.composition.sites_composition import SitesComposition
from apps.admin_api.composition.tenant_composition import TenantComposition

__all__ = ["AuthComposition", "BulkUploadsComposition", "EmployeesComposition", "KeysComposition", "MailComposition", "SitesComposition", "TenantComposition"]
