"""
@file     migrations/versions/0034_deletion_records.py
@module   Privacy
@description
  Creates deletion_records: one row for each time a person's face data was erased.
  In plain words: the row says which outside id was erased, by whom and when; it holds no name, no photo and no face data.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-003
@subtask  ST-API07-003-BE-01
@owasp    A01
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0034"
down_revision = "0033"
branch_labels = None
depends_on = None

RUNTIME_ROLES = "fdapi_app, fdapi_platform"


def _is_postgres() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "deletion_records",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("group_id", sa.String(64), nullable=False),
        sa.Column("external_user_id", sa.String(64), nullable=False),
        sa.Column("requested_by", sa.String(64), nullable=False),
        sa.Column("channel", sa.String(16), nullable=False),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_deletion_records_tenant_id", "deletion_records", ["tenant_id"])
    if _is_postgres():
        op.execute(f"GRANT SELECT, INSERT ON deletion_records TO {RUNTIME_ROLES}")
        RlsHelper().enable_for_table(op, "deletion_records")


def downgrade() -> None:
    if _is_postgres():
        RlsHelper().disable_for_table(op, "deletion_records")
    op.drop_table("deletion_records")
