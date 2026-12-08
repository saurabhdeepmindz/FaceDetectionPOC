"""
@file     migrations/versions/0013_tenants_sandbox_flag.py
@module   Platform tenants
@description
  Adds `sandbox` (true for the sandbox tenant that holds test keys) to `tenants`.
  In plain words: the tenant gate can tell a test tenant from a real one by reading the table.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (item 3 wiring; change-list item 89)
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-07
"""
import sqlalchemy as sa
from alembic import op

revision = "0013"
down_revision = "0012"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("tenants", sa.Column("sandbox", sa.Boolean(), nullable=False, server_default=sa.false()))


def downgrade() -> None:
    op.drop_column("tenants", "sandbox")
