"""
@file     migrations/versions/0033_liveness_pass_mark_connected.py
@module   Match policy
@description
  Moves the saved live-person pass mark to the new start value.
  In plain words: the pass mark was a record only until R88 (start 0.85, lowest 0.50); now the checks use it, it starts at 0.58 and the lowest is 0.58; a saved 0.85 (the old start) or a value under 0.58 becomes 0.58, so no tenant is suddenly stricter or weaker.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001
@subtask  ST-TEN06-001-BE-08
@contract C-TEN06-01
@owasp    A04
"""
from alembic import op

revision = "0033"
down_revision = "0032"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("UPDATE tenant_policy SET liveness_threshold = 0.58 WHERE liveness_threshold = 0.85 OR liveness_threshold < 0.58")
    op.execute("UPDATE parameter_values SET value = '58' WHERE key = 'liveness_threshold_pct' AND (value = '85' OR CAST(value AS integer) < 58)")


def downgrade() -> None:
    pass  # the old values are not restorable (and they were never used by the checks)
