"""
@file     migrations/versions/0031_parameter_decision_seen.py
@module   Tenant parameters
@description
  Adds the time a person saw the decision on their parameter request.
  In plain words: the person who asked sees a notice of the decision until they dismiss it; the dismissal is kept as a time; decisions made before this change count as seen.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-009
@subtask  ST-PLT05-009-BE-01
@contract C-PLT05-09
@owasp   A01
"""
import sqlalchemy as sa
from alembic import op

revision = "0031"
down_revision = "0030"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("parameter_requests", sa.Column("seen_at", sa.DateTime(timezone=True), nullable=True))
    op.execute("UPDATE parameter_requests SET seen_at = now() WHERE state <> 'waiting'")


def downgrade() -> None:
    op.drop_column("parameter_requests", "seen_at")
