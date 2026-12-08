"""
@file     migrations/versions/0011_biometrics.py
@module   Device API: enrolment
@description
  Creates employees and face_templates (vector 512, one current face per person, tenant lock).
  In plain words: PostgreSQL gets the vector type, the HNSW index and row-level security; SQLite gets plain tables for tests.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/migrations/versions/0011_biometrics.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-11
"""
import sqlalchemy as sa
from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0011"
down_revision = "0004"
branch_labels = None
depends_on = None

TABLES = ("employees", "face_templates")
RUNTIME_ROLES = "fdapi_app, fdapi_platform"


def _is_postgres() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def _vector_type():
    from pgvector.sqlalchemy import Vector

    return Vector(512).with_variant(sa.JSON(), "sqlite")


def upgrade() -> None:
    if _is_postgres():
        op.execute("CREATE EXTENSION IF NOT EXISTS vector")
    op.create_table(
        "employees",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("group_id", sa.String(64), nullable=False),
        sa.Column("external_user_id", sa.String(64), nullable=False),
        sa.Column("full_name", sa.String(200), nullable=False),
        sa.Column("metadata", sa.JSON(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("tenant_id", "group_id", "external_user_id", name="uq_employees_outside_id"),
    )
    op.create_index("ix_employees_tenant_id", "employees", ["tenant_id"])
    op.create_table(
        "face_templates",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("tenant_id", sa.Uuid(), sa.ForeignKey("tenants.id"), nullable=False),
        sa.Column("employee_id", sa.Uuid(), sa.ForeignKey("employees.id", ondelete="CASCADE"), nullable=False),
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("embedding", _vector_type(), nullable=False),
        sa.Column("model_version", sa.String(64), nullable=False),
        sa.Column("quality", sa.JSON(), nullable=False),
        sa.Column("is_current", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_face_templates_tenant_id", "face_templates", ["tenant_id"])
    op.create_index("uq_face_templates_one_current", "face_templates", ["employee_id"], unique=True,
                    postgresql_where=sa.text("is_current"), sqlite_where=sa.text("is_current"))
    if _is_postgres():
        op.execute("CREATE INDEX ix_face_templates_embedding ON face_templates USING hnsw (embedding vector_cosine_ops) "
                   "WITH (m = 16, ef_construction = 64)")
        for table in TABLES:
            op.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON {table} TO {RUNTIME_ROLES}")
            RlsHelper().enable_for_table(op, table)


def downgrade() -> None:
    if _is_postgres():
        for table in reversed(TABLES):
            RlsHelper().disable_for_table(op, table)
    op.drop_table("face_templates")
    op.drop_table("employees")
