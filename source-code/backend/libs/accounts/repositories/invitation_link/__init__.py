"""
@file     libs/accounts/repositories/invitation_link/__init__.py
@module   Session and credentials
@description
  Door of the invitation link store.
  In plain words: the only place other code imports the link store from.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/repositories/invitation_link/__init__.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-07
"""
from libs.accounts.repositories.invitation_link.contract import InvitationLinkRepository
from libs.accounts.repositories.invitation_link.database import InvitationLinkDatabaseRepository

__all__ = ["InvitationLinkDatabaseRepository", "InvitationLinkRepository"]
