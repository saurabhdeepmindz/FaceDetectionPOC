"""
@file     migrations/versions/0016_tenant_onboarding.py
@module   Platform tenants
@description
  Tenant onboarding columns, tenant_limits, the widened link purposes and the grants of the admin API.
  In plain words: a tenant can be created with its short code, number, delivery type, region and limits; links of all four purposes can be stored; the application and platform roles may use the account tables.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (pulled forward from the PLT-01 migration card; change-list item 113)
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-09
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0016"
down_revision = "0015"
branch_labels = None
depends_on = None

NEW_COLUMNS = (
    ("short_code", sa.String(40)),
    ("display_no", sa.Integer()),
    ("delivery_type", sa.String(20)),
    ("region", sa.String(40)),
    ("primary_contact", sa.String(200)),
    ("offboarded_at", sa.DateTime(timezone=True)),
    ("usage_retain_until", sa.DateTime(timezone=True)),
)
PURPOSES_OLD = "purpose in ('invitation', 'reset')"
PURPOSES_NEW = "purpose in ('invitation', 'reset', 'mfa_reset', 'both')"
SEQUENCE = "tenant_display_no_seq"
ACCOUNT_TABLES = ("admin_users", "admin_sessions", "mfa_factors", "password_history", "invitation_links")
APP, PLATFORM = "fdapi_app", "fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _set_purposes(condition: str) -> None:
    with op.batch_alter_table("invitation_links") as batch:
        batch.drop_constraint("ck_invitation_links_purpose", type_="check")
        batch.create_check_constraint("ck_invitation_links_purpose", condition)


def upgrade() -> None:
    for name, kind in NEW_COLUMNS:
        op.add_column("tenants", sa.Column(name, kind, nullable=True))
    op.create_index("ux_tenants_short_code_ci", "tenants", [sa.text("lower(short_code)")], unique=True)
    op.create_index("ux_tenants_display_no", "tenants", ["display_no"], unique=True)
    op.create_table(
        "tenant_limits",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("requests_per_minute", sa.Integer(), nullable=False),
        sa.Column("monthly_allowance", sa.Integer(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    _set_purposes(PURPOSES_NEW)
    if _pg():
        op.execute(f"CREATE SEQUENCE {SEQUENCE} START 1")
        op.execute(f"UPDATE tenants SET display_no = nextval('{SEQUENCE}') WHERE display_no IS NULL")
        op.execute(f"GRANT USAGE ON SEQUENCE {SEQUENCE} TO {PLATFORM}")
        op.execute(f"GRANT INSERT, UPDATE ON tenants TO {PLATFORM}")
        op.execute(f"GRANT SELECT ON tenant_limits TO {APP}")
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON tenant_limits TO {PLATFORM}")
        RlsHelper().enable_for_table(op, "tenant_limits")
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON idempotency_keys TO {PLATFORM}")
        for table in ACCOUNT_TABLES:
            op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON {table} TO {APP}, {PLATFORM}")


def downgrade() -> None:
    if _pg():
        for table in ACCOUNT_TABLES:
            op.execute(f"REVOKE SELECT, INSERT, UPDATE, DELETE ON {table} FROM {APP}, {PLATFORM}")
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON idempotency_keys FROM {PLATFORM}")
        RlsHelper().disable_for_table(op, "tenant_limits")
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON tenant_limits FROM {PLATFORM}")
        op.execute(f"REVOKE SELECT ON tenant_limits FROM {APP}")
        op.execute(f"REVOKE INSERT, UPDATE ON tenants FROM {PLATFORM}")
        op.execute(f"REVOKE USAGE ON SEQUENCE {SEQUENCE} FROM {PLATFORM}")
    _set_purposes(PURPOSES_OLD)
    op.drop_table("tenant_limits")
    if _pg():
        op.execute(f"DROP SEQUENCE {SEQUENCE}")
    op.drop_index("ux_tenants_display_no", table_name="tenants")
    op.drop_index("ux_tenants_short_code_ci", table_name="tenants")
    for name, _kind in reversed(NEW_COLUMNS):
        op.drop_column("tenants", name)
