"""
@file     migrations/versions/0028_devices.py
@module   Device registry
@description
  Creates the devices table with row-level security.
  In plain words: a device belongs to one tenant; only the hash of the pairing code and of the device key are kept; the tenant role may register and change a device of its own tenant; the platform role may find a device by the code and activate it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-001, US-API10-003
@subtask  ST-API10-001-BE-01
@contract C-API10-01
@owasp   A01 A02 A04 A09
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0028"
down_revision = "0027"
branch_labels = None
depends_on = None


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "devices",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False, index=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("device_type", sa.String(30), nullable=False),
        sa.Column("status", sa.String(10), nullable=False, server_default="pending"),
        sa.Column("created_by", sa.String(64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("paired_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_seen_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("key_id", sa.String(40), nullable=True),
        sa.Column("key_hash", sa.String(64), nullable=True),
        sa.Column("pairing_hash", sa.String(64), nullable=True),
        sa.Column("pairing_expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("status in ('pending', 'active', 'revoked')", name="ck_devices_status"),
    )
    op.create_index("ix_devices_pairing_hash", "devices", ["pairing_hash"], unique=True, postgresql_where=sa.text("pairing_hash is not null"))
    op.create_index("ix_devices_key_id", "devices", ["key_id"], unique=True, postgresql_where=sa.text("key_id is not null"))
    if _pg():
        op.execute("GRANT SELECT, INSERT, UPDATE ON devices TO fdapi_app")
        op.execute("GRANT SELECT, UPDATE ON devices TO fdapi_platform")
        RlsHelper().enable_for_table(op, "devices")


def downgrade() -> None:
    if _pg():
        RlsHelper().disable_for_table(op, "devices")
    op.drop_index("ix_devices_key_id", table_name="devices")
    op.drop_index("ix_devices_pairing_hash", table_name="devices")
    op.drop_table("devices")
