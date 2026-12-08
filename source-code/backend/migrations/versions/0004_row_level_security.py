"""
@file     migrations/versions/0004_row_level_security.py
@module   Access control
@description
  Row-level security: calls RlsHelper.enable_for_table for every tenant table of migrations 0001 to 0003.
  In plain words: the database keeps tenants apart under the repository filter; PostgreSQL only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/migrations/versions/0004_row_level_security.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-10
"""

from alembic import op

from migrations.rls_helper import RlsHelper

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

# Tables with a `tenant_id` column made by this epic (DR-11): admin_users (0001), idempotency_keys (0002),
# audit_log (0003). Later epics call RlsHelper from their own migration for the tables they add.
TENANT_TABLES = ("admin_users", "idempotency_keys", "audit_log")


def _is_postgres() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    """PostgreSQL only: SQLite has no row-level security, so nothing is done there."""
    if not _is_postgres():
        return
    helper = RlsHelper()
    for table in TENANT_TABLES:
        helper.enable_for_table(op, table)


def downgrade() -> None:
    if not _is_postgres():
        return
    helper = RlsHelper()
    for table in reversed(TENANT_TABLES):
        helper.disable_for_table(op, table)
