"""
@file     migrations/versions/0015_usage_monthly_and_grants.py
@module   Platform metering
@description
  Creates `usage_monthly` (checks, photos and rejected calls for each tenant and month, row-level security) and gives the runtime roles
  the table rights the request path needs: read tenants and api_keys, append to check_log and audit_log (found by the PG gate: the application role could not write the audit log).
  In plain words: the usage counter has a table; the device API can read keys and tenants and write its call log.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 91)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-04
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0015"
down_revision = "0014"
branch_labels = None
depends_on = None
ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "usage_monthly",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("month", sa.Date(), primary_key=True),
        sa.Column("checks", sa.BigInteger(), nullable=False, server_default="0"),
        sa.Column("photos", sa.BigInteger(), nullable=False, server_default="0"),
        sa.Column("rejected", sa.BigInteger(), nullable=False, server_default="0"),
    )
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON usage_monthly TO {ROLES}")
        op.execute(f"GRANT SELECT, INSERT ON check_log TO {ROLES}")
        op.execute(f"GRANT SELECT, INSERT ON audit_log TO {ROLES}")  # append only: the update trigger and the revoke of 0003 stay
        op.execute(f"GRANT USAGE ON SEQUENCE audit_log_id_seq TO {ROLES}")
        # A refusal of an unknown key has no tenant; the application role may append such rows (never read them).
        op.execute("CREATE POLICY audit_no_tenant_insert ON audit_log FOR INSERT TO fdapi_app WITH CHECK (tenant_id IS NULL)")
        op.execute(f"GRANT SELECT ON tenants TO {ROLES}")
        op.execute(f"GRANT SELECT ON api_keys TO {ROLES}")
        RlsHelper().enable_for_table(op, "usage_monthly")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "usage_monthly")
        op.execute(f"REVOKE SELECT ON api_keys FROM {ROLES}")
        op.execute("DROP POLICY IF EXISTS audit_no_tenant_insert ON audit_log")
        op.execute(f"REVOKE USAGE ON SEQUENCE audit_log_id_seq FROM {ROLES}")
        op.execute(f"REVOKE INSERT ON audit_log FROM {ROLES}")
        op.execute(f"REVOKE SELECT ON tenants FROM {ROLES}")
        op.execute(f"REVOKE SELECT, INSERT ON check_log FROM {ROLES}")
    op.drop_table("usage_monthly")
