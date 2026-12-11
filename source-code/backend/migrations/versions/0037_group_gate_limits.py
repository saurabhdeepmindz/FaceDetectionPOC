"""
@file     migrations/versions/0037_group_gate_limits.py
@module   Presence gate
@description
  Adds group_gate_limits and widens the tenant purge function to delete it.
  In plain words: the gate limits of a group are a tenant table under row-level security; the purge function of 0036 is replaced by one that also removes it, so an offboarded tenant can still be purged.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@owasp    A01 A03 A04 A09
"""
import importlib

import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0037"
down_revision = "0036"
branch_labels = None
depends_on = None

RUNTIME_ROLES = "fdapi_app, fdapi_platform"
NEW_TABLES = ("group_gate_limits",)


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _purge_function(with_limits: bool) -> str:
    """The function of 0035 rebuilt from its own list of tables, with the report tables of 0036 and, when asked, the new table in front (children before parents)."""
    earlier = importlib.import_module("migrations.versions.0035_tenant_purge")
    reports = importlib.import_module("migrations.versions.0036_report_jobs")
    original = earlier.BY_TENANT
    try:
        earlier.BY_TENANT = (NEW_TABLES if with_limits else ()) + (*reports.NEW_TABLES, *original)
        return earlier._function().replace("CREATE FUNCTION", "CREATE OR REPLACE FUNCTION", 1)
    finally:
        earlier.BY_TENANT = original


def upgrade() -> None:
    op.create_table(
        "group_gate_limits",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("group_id", sa.String(64), nullable=False),
        sa.Column("limits", sa.Text(), nullable=False),
        sa.Column("updated_by", sa.String(64), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("tenant_id", "group_id", name="uq_group_gate_limits_group"),
    )
    op.create_index("ix_group_gate_limits_tenant_id", "group_gate_limits", ["tenant_id"])
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON group_gate_limits TO {RUNTIME_ROLES}")
        for table in NEW_TABLES:
            RlsHelper().enable_for_table(op, table)
        op.execute(_purge_function(with_limits=True))


def downgrade() -> None:
    if _pg():
        op.execute(_purge_function(with_limits=False))
        for table in NEW_TABLES:
            RlsHelper().disable_for_table(op, table)
        op.execute(f"REVOKE SELECT, INSERT, UPDATE, DELETE ON group_gate_limits FROM {RUNTIME_ROLES}")
    op.drop_table("group_gate_limits")
