"""
@file     migrations/versions/0021_bulk_upload_jobs.py
@module   Bulk upload
@description
  Creates the three tables of the bulk upload: the job, its rows (the report) and the short-lived photo slots, each with row-level security.
  In plain words: the console starts a job, the worker updates it and deletes the photo slots; so SELECT, INSERT and UPDATE on jobs and rows, and SELECT, INSERT and DELETE on the slots.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-01
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0021"
down_revision = "0020"
branch_labels = None
depends_on = None

RUNTIME_ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "upload_jobs",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("created_by", sa.String(64), nullable=False),
        sa.Column("state", sa.String(16), nullable=False, server_default="queued"),
        sa.Column("total", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("processed", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("accepted", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("refused", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("state in ('queued', 'running', 'done', 'failed')", name="ck_upload_jobs_state"),
    )
    op.create_index("ix_upload_jobs_tenant_id", "upload_jobs", ["tenant_id"])
    op.create_table(
        "upload_job_rows",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("job_id", sa.Uuid(), sa.ForeignKey("upload_jobs.id"), nullable=False),
        sa.Column("row_no", sa.Integer(), nullable=False),
        sa.Column("employee_id", sa.String(64), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("group_id", sa.String(64), nullable=False),
        sa.Column("result", sa.String(16), nullable=False, server_default="pending"),
        sa.Column("reason_code", sa.String(64), nullable=True),
        sa.Column("hint", sa.String(200), nullable=True),
        sa.CheckConstraint("result in ('pending', 'accepted', 'refused')", name="ck_upload_job_rows_result"),
        sa.UniqueConstraint("job_id", "row_no", name="uq_upload_job_rows_row"),
    )
    op.create_index("ix_upload_job_rows_tenant_id", "upload_job_rows", ["tenant_id"])
    op.create_index("ix_upload_job_rows_job_id", "upload_job_rows", ["job_id"])
    op.create_table(
        "upload_job_photos",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("job_id", sa.Uuid(), sa.ForeignKey("upload_jobs.id"), nullable=False),
        sa.Column("row_no", sa.Integer(), nullable=False),
        sa.Column("sealed", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("job_id", "row_no", name="uq_upload_job_photos_row"),
    )
    op.create_index("ix_upload_job_photos_tenant_id", "upload_job_photos", ["tenant_id"])
    if _pg():
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON upload_jobs, upload_job_rows TO {RUNTIME_ROLES}")
        op.execute(f"GRANT SELECT, INSERT, DELETE ON upload_job_photos TO {RUNTIME_ROLES}")
        for table in ("upload_jobs", "upload_job_rows", "upload_job_photos"):
            RlsHelper().enable_for_table(op, table)


def downgrade() -> None:
    if _pg():
        for table in ("upload_job_photos", "upload_job_rows", "upload_jobs"):
            RlsHelper().disable_for_table(op, table)
        op.execute(f"REVOKE SELECT, INSERT, DELETE ON upload_job_photos FROM {RUNTIME_ROLES}")
        op.execute(f"REVOKE SELECT, INSERT, UPDATE ON upload_jobs, upload_job_rows FROM {RUNTIME_ROLES}")
    op.drop_table("upload_job_photos")
    op.drop_table("upload_job_rows")
    op.drop_table("upload_jobs")
