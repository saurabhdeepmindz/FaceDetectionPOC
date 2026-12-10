"""
@file     migrations/versions/0030_device_limit_and_auth_settings.py
@module   Device registry
@description
  Adds a request limit per device and a table for the platform sign-in settings.
  In plain words: a device may carry its own limit of requests a minute (empty means the tenant's limit); the lock limit and the idle minutes that the platform owner sets are kept in a small table of name and value, one row each.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10, EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-008, US-LGN01-005
@subtask  ST-API10-008-BE-01
@contract C-API10-08, C-LGN01-05
@owasp   A04 A05 A07
"""
import sqlalchemy as sa
from alembic import op

revision = "0030"
down_revision = "0029"
branch_labels = None
depends_on = None


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.add_column("devices", sa.Column("rate_limit_per_minute", sa.Integer(), nullable=True))
    op.create_table(
        "platform_auth_settings",
        sa.Column("name", sa.String(30), primary_key=True),
        sa.Column("value", sa.Integer(), nullable=False),
        sa.Column("updated_by", sa.String(64), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("name in ('lock_limit', 'idle_minutes')", name="ck_platform_auth_settings_name"),
    )
    if _pg():
        op.execute("GRANT SELECT ON platform_auth_settings TO fdapi_app")
        op.execute("GRANT SELECT, INSERT, UPDATE ON platform_auth_settings TO fdapi_platform")


def downgrade() -> None:
    op.drop_table("platform_auth_settings")
    op.drop_column("devices", "rate_limit_per_minute")
