"""
@file     libs/common/models/db_base_model.py
@module   Session and credentials
@description
  Shared SQLAlchemy base: one metadata for every table, so the migration tool sees them all.
  In plain words: the one parent class of all table classes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/db_base_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015, US-SEC01-018
@subtask  ST-SEC01-014-BE-02
"""
from sqlalchemy.orm import DeclarativeBase


class DbBase(DeclarativeBase):
    """
    @class DbBase
    @story US-SEC01-014, US-SEC01-015, US-SEC01-018
    @subtask ST-SEC01-014-BE-02
    In plain words: the parent of every table class; holds the shared metadata.
    @dependencies none
    Class RTM: US-SEC01-014, US-SEC01-015, US-SEC01-018 | ST-SEC01-014-BE-02 | no contract
    """
