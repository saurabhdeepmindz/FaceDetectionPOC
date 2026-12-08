"""
@file     migrations/versions/0012_face_templates_search_policy.py
@module   Device API: recognition
@description
  Replaces the tenant policy of `face_templates` with one that compares uuid to uuid, so PostgreSQL can use the HNSW index for the nearest search.
  In plain words: the lock is the same (a tenant sees only its own faces, and none when no tenant is bound), but the search takes 2 ms instead of 400 ms at 100,000 faces.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API02-017, US-API02-004
@subtask  ST-API02-017-IN-02
@owasp    A01 AC-SEC-API-02-20
Why: the shared policy text `tenant_id::text = current_setting(...)` casts the column to text; with that cast PostgreSQL did not use the HNSW index (full scan, 400 to 600 ms at 100,000 faces).
Here the setting is cast to uuid instead: `tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid`. Nothing bound (empty) gives NULL, so no rows; a value that is not a uuid is an error, so also no rows.
"""
from alembic import op

revision = "0012"
down_revision = "0011"
branch_labels = None
depends_on = None

NEW = "tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid"
OLD = "tenant_id::text = current_setting('app.tenant_id', true)"


def _swap(condition: str) -> None:
    if op.get_bind().dialect.name != "postgresql":
        return
    op.execute("DROP POLICY IF EXISTS tenant_isolation ON face_templates")
    op.execute(f"CREATE POLICY tenant_isolation ON face_templates USING ({condition}) WITH CHECK ({condition})")


def upgrade() -> None:
    _swap(NEW)


def downgrade() -> None:
    _swap(OLD)
