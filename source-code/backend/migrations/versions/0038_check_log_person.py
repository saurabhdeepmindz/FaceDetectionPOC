"""
@file     migrations/versions/0038_check_log_person.py
@module   Tenant dashboard
@description
  Adds the matched person's outside ID and the match score to the check log.
  In plain words: so the tenant can read "who was recognised and how well" on its own security audit trail. Both columns may be empty (a call with no person, an enrolment, an erased person). The application role gets one narrow right: it may clear the outside ID column (UPDATE on that one column), so that erasing a person removes the link from every earlier check; the rest of the log stays append-only.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-020, US-TEN01-021
@subtask  ST-TEN01-020-BE-01
@contract C-TEN01-20
@owasp    A01 A04
"""
import sqlalchemy as sa
from alembic import op

revision = "0038"
down_revision = "0037"
branch_labels = None
depends_on = None
ROLES = "fdapi_app, fdapi_platform"


def upgrade() -> None:
    op.add_column("check_log", sa.Column("external_user_id", sa.String(100), nullable=True))
    op.add_column("check_log", sa.Column("match_score", sa.Float(), nullable=True))
    op.create_index("ix_check_log_person", "check_log", ["tenant_id", "group_id", "external_user_id"])
    if op.get_bind().dialect.name == "postgresql":
        op.execute(f"GRANT UPDATE (external_user_id) ON check_log TO {ROLES}")


def downgrade() -> None:
    if op.get_bind().dialect.name == "postgresql":
        op.execute(f"REVOKE UPDATE (external_user_id) ON check_log FROM {ROLES}")
    op.drop_index("ix_check_log_person", table_name="check_log")
    op.drop_column("check_log", "match_score")
    op.drop_column("check_log", "external_user_id")
