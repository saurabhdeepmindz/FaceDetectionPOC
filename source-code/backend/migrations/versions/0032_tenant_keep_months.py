"""
@file     migrations/versions/0032_tenant_keep_months.py
@module   Tenants
@description
  How many months the usage records of an offboarded tenant are kept, per tenant.
  In plain words: a new number on each tenant (default 12, from 1 to 120); the platform changes it, and offboarding uses it.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-014
@subtask  ST-PLT01-014-BE-01
@contract C-PLT01-14
@owasp    A01
"""
import sqlalchemy as sa
from alembic import op

revision = "0032"
down_revision = "0031"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("tenants", sa.Column("keep_months", sa.Integer(), nullable=False, server_default="12"))
    op.create_check_constraint("ck_tenants_keep_months", "tenants", "keep_months between 1 and 120")


def downgrade() -> None:
    op.drop_constraint("ck_tenants_keep_months", "tenants", type_="check")
    op.drop_column("tenants", "keep_months")
