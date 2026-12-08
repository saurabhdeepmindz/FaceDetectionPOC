"""
@file     migrations/versions/0014_check_log.py
@module   Device API: call log
@description
  Creates the table `check_log` (one row for each device call, DR-12) with row-level security on the tenant.
  In plain words: every enrol, verify and identify call leaves one row with its outcome, reason code and timings; never a photo or a template.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 90)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-01
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0014"
down_revision = "0013"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "check_log",
        sa.Column("id", sa.Uuid(), primary_key=True, server_default=sa.text("gen_random_uuid()") if op.get_bind().dialect.name == "postgresql" else None),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("tenant_id", sa.Uuid(), nullable=False),
        sa.Column("key_prefix", sa.String(64), nullable=False),
        sa.Column("group_id", sa.String(100), nullable=False),
        sa.Column("call", sa.String(20), nullable=False),
        sa.Column("outcome", sa.String(30), nullable=False),
        sa.Column("reason_code", sa.String(60), nullable=True),
        sa.Column("request_id", sa.String(64), nullable=False),
        sa.Column("timings_ms", sa.JSON(), nullable=False),
        sa.Column("gate_figures", sa.JSON(), nullable=False),
        sa.Column("strictness_used", sa.String(20), nullable=True),
        sa.Column("liveness_pass_mark", sa.Float(), nullable=True),
        sa.Column("photos_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_test", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("old_template_version", sa.Integer(), nullable=True),
        sa.Column("new_template_version", sa.Integer(), nullable=True),
    )
    op.create_index("ix_check_log_tenant_time", "check_log", ["tenant_id", "occurred_at"])
    if op.get_bind().dialect.name == "postgresql":
        RlsHelper().enable_for_table(op, "check_log")


def downgrade() -> None:
    if op.get_bind().dialect.name == "postgresql":
        RlsHelper().disable_for_table(op, "check_log")
    op.drop_index("ix_check_log_tenant_time", table_name="check_log")
    op.drop_table("check_log")
