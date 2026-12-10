"""
@file     migrations/versions/0026_evaluation_runs.py
@module   Accuracy and speed dashboard
@description
  Migration 0026: the three tables of evaluation runs (a run, its results, its curve points).
  In plain words: a run keeps only counts, rates and curve points, never a picture or a template; the application roles may only read (the evaluation command inserts with the owner role); a tenant sees its own rows only.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-003, US-TEN10-006
@subtask  ST-TEN10-003-BE-01
@contract C-TEN10-01, C-TEN10-02
@owasp   A01 A04 A08 AC-SEC-TEN-17-10
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0026"
down_revision = "0025"
branch_labels = None
depends_on = None

ROLES = "fdapi_app, fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    op.create_table(
        "evaluation_runs",
        sa.Column("id", sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False, index=True),
        sa.Column("kind", sa.String(20), nullable=False),
        sa.Column("run_date", sa.Date(), nullable=False),
        sa.Column("dataset_label", sa.String(120), nullable=False),
        sa.Column("genuine_trials", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("impostor_trials", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("attack_trials", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("bona_fide_trials", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("model_version", sa.String(80), nullable=False),
        sa.Column("result_digest", sa.String(64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("kind in ('accuracy', 'load')", name="ck_evaluation_runs_kind"),
    )
    op.create_table(
        "evaluation_results",
        sa.Column("run_id", sa.BigInteger(), sa.ForeignKey("evaluation_runs.id"), primary_key=True),
        sa.Column("metric", sa.String(20), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), nullable=False, index=True),
        sa.Column("value", sa.Float(), nullable=False),
    )
    op.create_table(
        "evaluation_points",
        sa.Column("run_id", sa.BigInteger(), sa.ForeignKey("evaluation_runs.id"), primary_key=True),
        sa.Column("curve", sa.String(20), primary_key=True),
        sa.Column("x", sa.Float(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), nullable=False, index=True),
        sa.Column("a", sa.Float(), nullable=False),
        sa.Column("b", sa.Float(), nullable=False),
        sa.CheckConstraint("curve in ('threshold', 'spoof')", name="ck_evaluation_points_curve"),
    )
    if _pg():
        for table in ("evaluation_runs", "evaluation_results", "evaluation_points"):
            op.execute(f"GRANT SELECT ON {table} TO {ROLES}")  # read only: the evaluation command inserts with the owner role
            RlsHelper().enable_for_table(op, table)


def downgrade() -> None:
    if _pg():
        for table in ("evaluation_points", "evaluation_results", "evaluation_runs"):
            RlsHelper().disable_for_table(op, table)
    op.drop_table("evaluation_points")
    op.drop_table("evaluation_results")
    op.drop_table("evaluation_runs")
