"""
@file     migrations/versions/0040_delete_tenant_function.py
@module   Tenant lifecycle
@description
  Adds the database function delete_tenant_hard(tenant) so a Platform Super Administrator can permanently delete a tenant and all its child records in one transaction while preserving the immutable audit log.
  In plain words: deletes every record belonging to the tenant (users, sessions, employees, face templates, devices, keys, sites, limits, reports, usage, check history, deletion records) and then the tenant row itself; only the platform role may run it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-016
@subtask  ST-PLT01-016-BE-01
@owasp    A01 A04
"""
import importlib

from alembic import op

revision = "0040"
down_revision = "0039"
branch_labels = None
depends_on = None


def _is_postgres() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _delete_function() -> str:
    purge = importlib.import_module("migrations.versions.0035_tenant_purge")
    reports = importlib.import_module("migrations.versions.0036_report_jobs")
    limits = importlib.import_module("migrations.versions.0037_group_gate_limits")
    by_tenant = (*limits.NEW_TABLES, *reports.NEW_TABLES, "deletion_records", *purge.BY_TENANT, "admin_users", "sites")
    lines = [
        "CREATE OR REPLACE FUNCTION delete_tenant_hard(p_tenant uuid) RETURNS integer",
        "LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $fn$",
        "DECLARE total integer := 0; got integer;",
        "BEGIN",
        "  IF NOT EXISTS (SELECT 1 FROM tenants WHERE id = p_tenant) THEN RETURN -1; END IF;",
        "  PERFORM set_config('app.tenant_id', p_tenant::text, true);",
    ]
    for table in purge.BY_USER:
        lines.append(f"  DELETE FROM {table} WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant); GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    lines.append("  DELETE FROM reset_requests WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant) OR approver_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant); GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    for table in by_tenant:
        lines.append(f"  DELETE FROM {table} WHERE tenant_id = p_tenant; GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    lines += [
        "  DELETE FROM tenants WHERE id = p_tenant; GET DIAGNOSTICS got = ROW_COUNT; total := total + got;",
        "  RETURN total;",
        "END;",
        "$fn$",
    ]
    return "\n".join(lines)


def upgrade() -> None:
    if _is_postgres():
        op.execute(_delete_function())
        op.execute("REVOKE ALL ON FUNCTION delete_tenant_hard(uuid) FROM PUBLIC")
        op.execute("GRANT EXECUTE ON FUNCTION delete_tenant_hard(uuid) TO fdapi_platform")


def downgrade() -> None:
    if _is_postgres():
        op.execute("DROP FUNCTION IF EXISTS delete_tenant_hard(uuid)")
