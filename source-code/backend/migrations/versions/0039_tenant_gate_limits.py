"""
@file     migrations/versions/0039_tenant_gate_limits.py
@module   Match policy
@description
  Adds five nullable gate-limit columns to tenant_policy.
  In plain words: a tenant may hold its own smallest face height, distance from the centre and head turn, nod and roll limits; a column left empty (NULL) means the platform standard, so every existing row keeps behaving as before. Row-level security and grants of the table are unchanged.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source none (R133)
@lld-synced v0.1
@status   built
@story    US-TEN06-020
@subtask  ST-TEN06-020-BE-02
@owasp    A01 A03 A04
"""
import sqlalchemy as sa
from alembic import op

revision = "0039"
down_revision = "0038"
branch_labels = None
depends_on = None

COLUMNS = ("min_face_height_percent", "max_centre_offset_percent", "max_yaw_deg", "max_pitch_deg", "max_roll_deg")


def upgrade() -> None:
    with op.batch_alter_table("tenant_policy") as table:
        for name in COLUMNS:
            table.add_column(sa.Column(name, sa.Integer(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("tenant_policy") as table:
        for name in COLUMNS:
            table.drop_column(name)
