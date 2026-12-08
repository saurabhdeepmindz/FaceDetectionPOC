"""
@file     libs/employees/repositories/enrolment_job/database.py
@module   Session and credentials
@description
  DatabaseEnrolmentJobRepository tenant filter on every method.
  In plain words: DatabaseEnrolmentJobRepository tenant filter on every method. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/employees/repositories/enrolment_job/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-11
@contract C-TEN03-03
"""

class DatabaseEnrolmentJobRepository:
    """
    @class DatabaseEnrolmentJobRepository
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-11
    @contract C-TEN03-03
    @owasp A01 AC-SEC-TEN-10-02
    In plain words: DatabaseEnrolmentJobRepository tenant filter on every method.
    @dependencies none
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-11 | C-TEN03-03 | A01 AC-SEC-TEN-10-02
    """

    def run(self):
        """
        @method DatabaseEnrolmentJobRepository.run
        @story US-TEN03-003
        """
        # TODO: A job id of tenant B returns nothing: the job is read with the tenant filter
        raise NotImplementedError

