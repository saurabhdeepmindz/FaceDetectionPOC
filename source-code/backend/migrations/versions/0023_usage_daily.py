"""
@file     migrations/versions/0023_usage_daily.py
@module   Tenant usage
@description
  Creates usage_daily (checks and photos for each tenant and IST day) with row-level security.
  In plain words: the metering writes it with the monthly row in one transaction; the console reads it.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-01
@contract C-TEN08-01
@owasp   A01 A04 AC-SEC-TEN-15-01
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0023"
down_revision = "0022"
branch_labels = None
depends_on = None

ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "usage_daily",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("day", sa.Date(), primary_key=True),
        sa.Column("checks", sa.BigInteger(), nullable=False, server_default="0"),
        sa.Column("photos", sa.BigInteger(), nullable=False, server_default="0"),
    )
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON usage_daily TO {ROLES}")
        RlsHelper().enable_for_table(op, "usage_daily")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "usage_daily")
    op.drop_table("usage_daily")
