"""
@file     migrations/versions/0018_reset_requests.py
@module   Accounts
@description
  Creates the reset_requests table and gives the platform role the rights the reset routes need.
  In plain words: a person asks for a password or app reset, an approver decides; the table holds who, what, state and times, no link and no address.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-05
@contract C-LGN01-10
"""
import sqlalchemy as sa
from alembic import op

revision = "0018"
down_revision = "0017"
branch_labels = None
depends_on = None

PLATFORM = "fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "reset_requests",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("user_id", sa.Uuid(), sa.ForeignKey("admin_users.id"), nullable=False),
        sa.Column("kind", sa.String(16), nullable=False),
        sa.Column("state", sa.String(16), nullable=False, server_default="pending"),
        sa.Column("requested_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("approver_id", sa.Uuid(), sa.ForeignKey("admin_users.id"), nullable=True),
        sa.CheckConstraint("kind in ('password', 'second_factor', 'both')", name="ck_reset_requests_kind"),
        sa.CheckConstraint("state in ('pending', 'approved', 'replaced', 'expired')", name="ck_reset_requests_state"),
    )
    op.create_index("ix_reset_requests_user_id", "reset_requests", ["user_id"])
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON reset_requests TO {PLATFORM}")


def downgrade() -> None:
    if _pg():
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON reset_requests FROM {PLATFORM}")
    op.drop_index("ix_reset_requests_user_id", table_name="reset_requests")
    op.drop_table("reset_requests")
