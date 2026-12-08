"""
@file     libs/employees/repositories/face_template/database.py
@module   Security test set
@description
  select_current. add_versioned refuses a row with no model version; select_current takes templates of the active model version only; always with the tenant filter.
  In plain words: select_current. add_versioned refuses a row with no model version; select_current takes templates of the active model version only; always with the tenant filter. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/employees/repositories/face_template/database.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-007
@subtask  ST-API07-007-BE-01
"""

class DatabaseFaceTemplateRepository:
    """
    @class DatabaseFaceTemplateRepository
    @story US-API07-007
    @subtask ST-API07-007-BE-01
    @owasp A01 AC-SEC-API-07-20
    In plain words: select_current. add_versioned refuses a row with no model version; select_current takes templates of the active model version only; always with the tenant filter.
    @dependencies none
    Class RTM: US-API07-007 | ST-API07-007-BE-01 | no contract | A01 AC-SEC-API-07-20
    """

    def add_versioned(self):
        """
        @method DatabaseFaceTemplateRepository.add_versioned
        @story US-API07-007
        """
        # TODO: Row-level security limits template rows to the tenant of the transaction
        raise NotImplementedError

