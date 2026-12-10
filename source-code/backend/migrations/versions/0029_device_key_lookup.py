"""
@file     migrations/versions/0029_device_key_lookup.py
@module   Device registry
@description
  Lets the request path find one device by the id of its key.
  In plain words: the device API does not know the tenant before it has read the key; two narrow policies let the application role see and mark seen only the one row whose key id the server has just declared for this transaction.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-006, US-API10-007
@subtask  ST-API10-006-BE-01
@contract C-API10-06
@owasp   A01 A02 A04 A07
"""
from alembic import op

revision = "0029"
down_revision = "0028"
branch_labels = None
depends_on = None

APP = "fdapi_app"
DECLARED = "key_id = current_setting('app.device_key_id', true)"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    if _pg():
        op.execute(f"CREATE POLICY device_key_read ON devices FOR SELECT TO {APP} USING ({DECLARED})")
        op.execute(f"CREATE POLICY device_key_seen ON devices FOR UPDATE TO {APP} USING ({DECLARED}) WITH CHECK ({DECLARED})")


def downgrade() -> None:
    if _pg():
        op.execute("DROP POLICY IF EXISTS device_key_seen ON devices")
        op.execute("DROP POLICY IF EXISTS device_key_read ON devices")
