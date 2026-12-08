"""
@file     migrations/versions/0003_sites.py
@module   Platform security
@description
  revision: table sites with status column; name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0006).
  In plain words: revision: table sites with status column; name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0006). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/migrations/versions/0003_sites.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-04
@contract C-TEN04-01
"""

# revision: table sites with status column; name_key and the unique index; row-level security is applied by EPIC-SEC-01 (migration 0006)
# TODO: write the steps named in the LLD row for this file (migration: upgrade and downgrade; helper: the functions named)
def upgrade():
    raise NotImplementedError

def downgrade():
    raise NotImplementedError
