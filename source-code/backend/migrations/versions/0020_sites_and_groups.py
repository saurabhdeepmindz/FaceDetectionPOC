"""
@file     migrations/versions/0020_sites_and_groups.py
@module   Sites and groups
@description
  Creates the sites table (a site or a group, one flat kind) with row-level security and the rights of the two runtime roles.
  In plain words: the console adds, renames and deactivates entries, so the roles get SELECT, INSERT and UPDATE; no DELETE (an entry is deactivated, never deleted).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002
@subtask  ST-TEN04-001-BE-04
@contract C-TEN04-01
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0020"
down_revision = "0019"
branch_labels = None
depends_on = None

RUNTIME_ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "sites",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("site_id", sa.String(64), nullable=False),
        sa.Column("name", sa.String(60), nullable=False),
        sa.Column("name_key", sa.String(60), nullable=False),
        sa.Column("state", sa.String(16), nullable=False, server_default="active"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("state in ('active', 'deactivated')", name="ck_sites_state"),
        sa.UniqueConstraint("tenant_id", "site_id", name="uq_sites_site_id"),
        sa.UniqueConstraint("tenant_id", "name_key", name="uq_sites_name_key"),
    )
    op.create_index("ix_sites_tenant_id", "sites", ["tenant_id"])
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON sites TO {RUNTIME_ROLES}")
        RlsHelper().enable_for_table(op, "sites")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "sites")
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON sites FROM {RUNTIME_ROLES}")
    op.drop_index("ix_sites_tenant_id", table_name="sites")
    op.drop_table("sites")
