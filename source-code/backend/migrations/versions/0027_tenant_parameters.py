"""
@file     migrations/versions/0027_tenant_parameters.py
@module   Tenant parameters
@description
  Creates parameter_values (the value in force) and parameter_requests (every request with who, when and the decision), with row-level security.
  In plain words: a tenant asks, a platform administrator decides; the app role can ask and withdraw but cannot write a value; only the platform role writes a value; nothing is ever deleted.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001, US-PLT05-002, US-PLT05-005
@subtask  ST-PLT05-001-BE-01
@contract C-PLT05-01, C-PLT05-02, C-PLT05-05
@owasp   A01 A03 A04 A09 AC-SEC-PLT05-001
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0027"
down_revision = "0026"
branch_labels = None
depends_on = None


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "parameter_requests",
        sa.Column("id", sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False, index=True),
        sa.Column("key", sa.String(40), nullable=False),
        sa.Column("old_value", sa.String(40), nullable=False),
        sa.Column("new_value", sa.String(40), nullable=False),
        sa.Column("reason", sa.String(300), nullable=False),
        sa.Column("state", sa.String(12), nullable=False, server_default="waiting"),
        sa.Column("origin", sa.String(10), nullable=False, server_default="tenant"),
        sa.Column("requested_by", sa.String(64), nullable=False),
        sa.Column("requested_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("decided_by", sa.String(64), nullable=True),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("decision_note", sa.String(300), nullable=True),
        sa.CheckConstraint("state in ('waiting', 'approved', 'rejected', 'withdrawn', 'expired')", name="ck_parameter_requests_state"),
        sa.CheckConstraint("origin in ('tenant', 'platform')", name="ck_parameter_requests_origin"),
    )
    op.create_index("ux_parameter_requests_waiting", "parameter_requests", ["tenant_id", "key"], unique=True, postgresql_where=sa.text("state = 'waiting'"))
    op.create_table(
        "parameter_values",
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), primary_key=True),
        sa.Column("key", sa.String(40), primary_key=True),
        sa.Column("value", sa.String(40), nullable=False),
        sa.Column("request_id", sa.BigInteger(), sa.ForeignKey("parameter_requests.id"), nullable=False),
        sa.Column("set_by", sa.String(64), nullable=False),
        sa.Column("set_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    if _pg():
        op.execute("GRANT SELECT, INSERT, UPDATE ON parameter_requests TO fdapi_app, fdapi_platform")
        op.execute("GRANT USAGE, SELECT ON SEQUENCE parameter_requests_id_seq TO fdapi_app, fdapi_platform")
        op.execute("GRANT SELECT ON parameter_values TO fdapi_app")  # the app role reads a value; only the platform role writes one
        op.execute("GRANT SELECT, INSERT, UPDATE ON parameter_values TO fdapi_platform")
        for table in ("parameter_requests", "parameter_values"):
            RlsHelper().enable_for_table(op, table)


def downgrade() -> None:
    if _pg():
        for table in ("parameter_values", "parameter_requests"):
            RlsHelper().disable_for_table(op, table)
    op.drop_table("parameter_values")
    op.drop_index("ux_parameter_requests_waiting", table_name="parameter_requests")
    op.drop_table("parameter_requests")
