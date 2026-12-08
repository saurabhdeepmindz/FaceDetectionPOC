"""
@file     migrations/versions/0009_invitations.py
@module   Input handling
@description
  Alembic revision: table invitations; row-level security policy; unique token_hash; adds admin_users.status if the 0002 revision lacks it.
  In plain words: Alembic revision: table invitations; row-level security policy; unique token_hash; adds admin_users.status if the 0002 revision lacks it. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/migrations/versions/0009_invitations.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-14
@contract C-TEN09-02
"""

# Alembic revision: table invitations; row-level security policy; unique token_hash; adds admin_users.status if the 0002 revision lacks it
# TODO: write the steps named in the LLD row for this file (migration: upgrade and downgrade; helper: the functions named)
def upgrade():
    raise NotImplementedError

def downgrade():
    raise NotImplementedError
