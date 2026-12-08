"""
@file     migrations/versions/0019_api_keys_console_grants.py
@module   Session and credentials
@description
  Gives the platform role the rights the key console needs on api_keys.
  In plain words: the console makes and revokes keys, so it needs INSERT and UPDATE next to the SELECT it already had; no DELETE (a key is revoked, never deleted).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-02
@contract C-TEN05-01
"""
from alembic import op

revision = "0019"
down_revision = "0018"
branch_labels = None
depends_on = None

PLATFORM = "fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    if _pg():
        op.execute(f"GRANT INSERT, UPDATE ON api_keys TO {PLATFORM}")


def downgrade() -> None:
    if _pg():
        op.execute(f"REVOKE INSERT, UPDATE ON api_keys FROM {PLATFORM}")
