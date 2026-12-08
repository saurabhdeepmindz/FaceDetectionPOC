"""
@file     migrations/versions/0022_tenant_features_and_warnings.py
@module   Tenant limits
@description
  Creates tenant_features (capability switches) and allowance_warnings (the 80 per cent flag), each with row-level security.
  In plain words: the device API only reads the switches; the platform role writes them and the warning flags.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-007, US-PLT02-008
@subtask  ST-PLT02-007-BE-03
@owasp   A01 A04 AC-SEC-PLT-06-05
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0022"
down_revision = "0021"
branch_labels = None
depends_on = None

APP = "fdapi_app"
PLATFORM = "fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "tenant_features",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("feature", sa.String(40), primary_key=True),
        sa.Column("enabled", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_table(
        "allowance_warnings",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("month", sa.Date(), primary_key=True),
        sa.Column("raised_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    if _pg():
        op.execute(f"GRANT SELECT ON tenant_features TO {APP}")
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON tenant_features TO {PLATFORM}")
        op.execute(f"GRANT SELECT ON allowance_warnings TO {APP}")
        op.execute(f"GRANT SELECT, INSERT ON allowance_warnings TO {PLATFORM}")
        RlsHelper().enable_for_table(op, "tenant_features")
        RlsHelper().enable_for_table(op, "allowance_warnings")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "allowance_warnings")
        RlsHelper().disable_for_table(op, "tenant_features")
    op.drop_table("allowance_warnings")
    op.drop_table("tenant_features")
