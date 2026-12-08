"""
@file     migrations/versions/0005_verification_logs.py
@module   Access control
@description
  downgrade: table verification_logs partitioned by month; row-level security; INSERT and SELECT only for the application role.
  In plain words: downgrade: table verification_logs partitioned by month; row-level security; INSERT and SELECT only for the application role. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/migrations/versions/0005_verification_logs.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-001
@subtask  ST-TEN07-001-BE-01
@contract C-TEN07-05
"""

# downgrade: table verification_logs partitioned by month; row-level security; INSERT and SELECT only for the application role
# TODO: write the steps named in the LLD row for this file (migration: upgrade and downgrade; helper: the functions named)
def upgrade():
    raise NotImplementedError

def downgrade():
    raise NotImplementedError
