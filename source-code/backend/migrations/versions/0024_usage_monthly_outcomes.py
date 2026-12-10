"""
@file     migrations/versions/0024_usage_monthly_outcomes.py
@module   Platform usage
@description
  Adds the outcome columns the platform usage report shows to `usage_monthly`: matched, not matched and spoof (the existing `rejected` column holds the refused calls).
  In plain words: one more look at what each tenant's calls ended in, month by month; the figures start at zero.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-001, US-PLT03-003
@subtask  ST-PLT03-001-BE-01
@contract C-PLT03-01
"""
import sqlalchemy as sa
from alembic import op

revision = "0024"
down_revision = "0023"
branch_labels = None
depends_on = None

COLUMNS = ("matched", "not_matched", "spoof")


def upgrade() -> None:
    for name in COLUMNS:
        op.add_column("usage_monthly", sa.Column(name, sa.BigInteger(), nullable=False, server_default="0"))


def downgrade() -> None:
    for name in reversed(COLUMNS):
        op.drop_column("usage_monthly", name)
