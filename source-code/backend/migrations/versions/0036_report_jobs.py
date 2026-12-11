"""
@file     migrations/versions/0036_report_jobs.py
@module   Reports
@description
  Adds report_jobs and report_schedules and widens the tenant purge function to delete them.
  In plain words: the report jobs and schedules are tenant tables under row-level security; the purge function of 0035 is replaced by one that also removes them, so an offboarded tenant can still be purged.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-01
@owasp    A01 A03 A04 A09
"""
import importlib

import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0036"
down_revision = "0035"
branch_labels = None
depends_on = None

RUNTIME_ROLES = "fdapi_app, fdapi_platform"
NEW_TABLES = ("report_jobs", "report_schedules")


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _purge_function(with_reports: bool) -> str:
    """The function of 0035 rebuilt from its own list of tables, with or without the two new ones in front (children before parents)."""
    earlier = importlib.import_module("migrations.versions.0035_tenant_purge")
    original = earlier.BY_TENANT
    try:
        earlier.BY_TENANT = (*NEW_TABLES, *original) if with_reports else original
        return earlier._function().replace("CREATE FUNCTION", "CREATE OR REPLACE FUNCTION", 1)
    finally:
        earlier.BY_TENANT = original


def upgrade() -> None:
    op.create_table(
        "report_jobs",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("requested_by", sa.String(64), nullable=False),
        sa.Column("kind", sa.String(32), nullable=False),
        sa.Column("first_day", sa.Date(), nullable=False),
        sa.Column("last_day", sa.Date(), nullable=False),
        sa.Column("gate", sa.String(100), nullable=True),
        sa.Column("state", sa.String(16), nullable=False, server_default="queued"),
        sa.Column("schedule_id", sa.Uuid(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("row_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("file_name", sa.String(120), nullable=True),
        sa.Column("content", sa.Text(), nullable=True),
        sa.Column("failure", sa.String(64), nullable=True),
        sa.CheckConstraint("state in ('queued', 'running', 'done', 'failed', 'expired')", name="ck_report_jobs_state"),
    )
    op.create_index("ix_report_jobs_tenant_id", "report_jobs", ["tenant_id"])
    op.create_table(
        "report_schedules",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("created_by", sa.String(64), nullable=False),
        sa.Column("kind", sa.String(32), nullable=False),
        sa.Column("gate", sa.String(100), nullable=True),
        sa.Column("every", sa.String(8), nullable=False),
        sa.Column("days", sa.Integer(), nullable=False),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("next_run_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("last_job_id", sa.Uuid(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("every in ('daily', 'weekly', 'monthly')", name="ck_report_schedules_every"),
        sa.CheckConstraint("days between 1 and 31", name="ck_report_schedules_days"),
    )
    op.create_index("ix_report_schedules_tenant_id", "report_schedules", ["tenant_id"])
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON report_jobs TO {RUNTIME_ROLES}")
        op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON report_schedules TO {RUNTIME_ROLES}")
        for table in NEW_TABLES:
            RlsHelper().enable_for_table(op, table)
        op.execute(_purge_function(with_reports=True))


def downgrade() -> None:
    if _pg():
        op.execute(_purge_function(with_reports=False))
        for table in NEW_TABLES:
            RlsHelper().disable_for_table(op, table)
        op.execute(f"REVOKE SELECT, INSERT, UPDATE, DELETE ON report_schedules FROM {RUNTIME_ROLES}")
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON report_jobs FROM {RUNTIME_ROLES}")
    op.drop_table("report_schedules")
    op.drop_table("report_jobs")
