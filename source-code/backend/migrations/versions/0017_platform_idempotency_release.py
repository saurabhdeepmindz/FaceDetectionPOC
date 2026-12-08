"""
@file     migrations/versions/0017_platform_idempotency_release.py
@module   Platform tenants
@description
  Lets the platform role free an in-progress idempotency key and remove expired ones.
  In plain words: when creating a tenant fails after its key was taken, the key is freed so the caller can try again; found by the whole-stack journey.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (change-list item 121)
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-10
"""
from alembic import op

revision = "0017"
down_revision = "0016"
branch_labels = None
depends_on = None

PLATFORM = "fdapi_platform"


def _pg() -> bool:
    return op.get_bind().dialect.name == "postgresql"


def upgrade() -> None:
    if _pg():
        op.execute(f"GRANT DELETE ON idempotency_keys TO {PLATFORM}")


def downgrade() -> None:
    if _pg():
        op.execute(f"REVOKE DELETE ON idempotency_keys FROM {PLATFORM}")
