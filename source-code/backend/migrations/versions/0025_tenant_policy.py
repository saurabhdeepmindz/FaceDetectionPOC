"""
@file     migrations/versions/0025_tenant_policy.py
@module   Match policy
@description
  Creates tenant_policy: the four match values of a tenant, with row-level security.
  In plain words: one row a tenant; a tenant with no row uses the defaults; the check reads it, the Administrator changes it.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-001-BE-01
@contract C-TEN06-01, C-TEN06-02, C-TEN06-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-13-01
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0025"
down_revision = "0024"
branch_labels = None
depends_on = None

ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "tenant_policy",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("match_threshold", sa.Float(), nullable=False),
        sa.Column("min_face_px", sa.Integer(), nullable=False),
        sa.Column("max_head_angle_deg", sa.Integer(), nullable=False),
        sa.Column("liveness_threshold", sa.Float(), nullable=False),
        sa.Column("updated_by", sa.String(64), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON tenant_policy TO {ROLES}")
        RlsHelper().enable_for_table(op, "tenant_policy")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "tenant_policy")
    op.drop_table("tenant_policy")
