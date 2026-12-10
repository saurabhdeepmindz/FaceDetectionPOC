"""
@file     migrations/versions/0035_tenant_purge.py
@module   Tenant lifecycle
@description
  Adds tenants.purged_at and the database function purge_offboarded_tenant(tenant), the only way to delete the records of an offboarded tenant after its keep period.
  In plain words: the function refuses unless the tenant is offboarded, its keep date has passed and it was not purged before, so it can never touch a live tenant; it deletes the tenant's records (people, keys, devices, groups, limits, settings, usage, check history, accounts and their sessions) in one transaction and stamps purged_at; the tenant row, the audit trail and the deletion records stay. Only the platform role may run it. No table gets a wider delete grant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-015
@subtask  ST-PLT01-015-BE-01
@owasp    A01 A04
"""
import sqlalchemy as sa
from alembic import op

revision = "0035"
down_revision = "0034"
branch_labels = None
depends_on = None

# Children before parents. Kept on purpose: tenants (the stamped row), audit_log (its own retention), deletion_records (the privacy trail).
BY_TENANT = (
    "upload_job_photos", "upload_job_rows", "upload_jobs", "face_templates", "employees",
    "evaluation_points", "evaluation_results", "evaluation_runs",
    "check_log", "usage_daily", "usage_monthly", "allowance_warnings",
    "devices", "api_keys", "parameter_values", "parameter_requests", "tenant_policy", "tenant_limits", "tenant_features", "idempotency_keys",
)
BY_USER = ("admin_sessions", "invitation_links", "mfa_factors", "password_history")


def _is_postgres() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _function() -> str:
    lines = [
        "CREATE FUNCTION purge_offboarded_tenant(p_tenant uuid) RETURNS integer",
        "LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $fn$",
        "DECLARE total integer := 0; got integer; due boolean;",
        "BEGIN",
        "  SELECT (status = 'offboarded' AND usage_retain_until IS NOT NULL AND usage_retain_until <= now() AND purged_at IS NULL) INTO due FROM tenants WHERE id = p_tenant;",
        "  IF due IS NOT TRUE THEN RAISE EXCEPTION 'tenant is not due for purge' USING ERRCODE = 'P0001'; END IF;",
        "  PERFORM set_config('app.tenant_id', p_tenant::text, true);",
    ]
    for table in BY_USER:
        lines.append(f"  DELETE FROM {table} WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant); GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    lines.append("  DELETE FROM reset_requests WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant) OR approver_id IN (SELECT id FROM admin_users WHERE tenant_id = p_tenant); GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    for table in (*BY_TENANT, "admin_users", "sites"):
        lines.append(f"  DELETE FROM {table} WHERE tenant_id = p_tenant; GET DIAGNOSTICS got = ROW_COUNT; total := total + got;")
    lines += ["  UPDATE tenants SET purged_at = now() WHERE id = p_tenant;", "  RETURN total;", "END;", "$fn$"]
    return "\n".join(lines)


def upgrade() -> None:
    op.add_column("tenants", sa.Column("purged_at", sa.DateTime(timezone=True), nullable=True))
    if _is_postgres():
        op.execute(_function())
        op.execute("REVOKE ALL ON FUNCTION purge_offboarded_tenant(uuid) FROM PUBLIC")
        op.execute("GRANT EXECUTE ON FUNCTION purge_offboarded_tenant(uuid) TO fdapi_platform")


def downgrade() -> None:
    if _is_postgres():
        op.execute("DROP FUNCTION IF EXISTS purge_offboarded_tenant(uuid)")
    op.drop_column("tenants", "purged_at")
