"""
@file     libs/employees/repositories/face_template/database.py
@module   Session and credentials
@description
  Integrator developer can trust that only a face template is kept, never the photo.
  In plain words: Integrator developer can trust that only a face template is kept, never the photo. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/employees/repositories/face_template/database.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-004
@subtask  ST-API01-004-BE-09
"""

class DatabaseFaceTemplateRepository:
    """
    @class DatabaseFaceTemplateRepository
    @story US-API01-004
    @subtask ST-API01-004-BE-09
    @owasp A01 AC-SEC-API-01-16
    In plain words: Integrator developer can trust that only a face template is kept, never the photo.
    @dependencies none
    Class RTM: US-API01-004 | ST-API01-004-BE-09 | no contract | A01 AC-SEC-API-01-16
    """

    def retire_current(self):
        """
        @method DatabaseFaceTemplateRepository.retire_current
        @story US-API01-004
        """
        # TODO: Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced
        raise NotImplementedError

    def add_current(self):
        """
        @method DatabaseFaceTemplateRepository.add_current
        @story US-API01-004
        """
        # TODO: Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced
        raise NotImplementedError

