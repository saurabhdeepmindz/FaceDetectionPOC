"""
@file     migrations/versions/0000_tenants_base.py
@module   Data and migrations
@description
  First migration: table tenants (id, name, status with a check on the three statuses, created_at). EPIC-PLT-01 extends it.
  In plain words: a tenant has a name and one of three statuses; the database itself refuses any other status.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/migrations/versions/0000_tenants_base.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-06
"""
import sqlalchemy as sa
from alembic import op

revision = "0000"
down_revision = None
branch_labels = None
depends_on = None

STATUSES = ("active", "suspended", "offboarded")


def upgrade() -> None:
    op.create_table(
        "tenants",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("status", sa.String(20), nullable=False, server_default="active"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("status in ('active', 'suspended', 'offboarded')", name="ck_tenants_status"),
    )
    op.create_index("ix_tenants_status", "tenants", ["status"])


def downgrade() -> None:
    op.drop_index("ix_tenants_status", table_name="tenants")
    op.drop_table("tenants")
