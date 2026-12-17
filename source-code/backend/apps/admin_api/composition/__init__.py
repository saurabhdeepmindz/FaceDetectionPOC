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
from apps.admin_api.composition.auth_settings_composition import AuthSettingsComposition
from apps.admin_api.composition.bulk_uploads_composition import BulkUploadsComposition
from apps.admin_api.composition.dashboard_composition import DashboardComposition
from apps.admin_api.composition.devices_composition import DevicesComposition
from apps.admin_api.composition.employees_composition import EmployeesComposition
from apps.admin_api.composition.enrolment_composition import EnrolmentComposition
from apps.admin_api.composition.keys_composition import KeysComposition
from apps.admin_api.composition.logs_composition import LogsComposition
from apps.admin_api.composition.mail_composition import MailComposition
from apps.admin_api.composition.models_composition import ModelsComposition
from apps.admin_api.composition.parameters_composition import ParametersComposition
from apps.admin_api.composition.policy_composition import PolicyComposition
from apps.admin_api.composition.sites_composition import SitesComposition
from apps.admin_api.composition.tenant_composition import TenantComposition
from apps.admin_api.composition.usage_composition import UsageComposition

__all__ = ["AuthComposition", "AuthSettingsComposition", "BulkUploadsComposition", "DashboardComposition", "DevicesComposition", "EmployeesComposition", "EnrolmentComposition", "KeysComposition", "LogsComposition", "PolicyComposition", "MailComposition", "ModelsComposition", "ParametersComposition", "SitesComposition", "TenantComposition", "UsageComposition"]
