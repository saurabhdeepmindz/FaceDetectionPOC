"""
@file     apps/admin_api/presenters/job_report_presenter.py
@module   Audit and logging
@description
  The bulk job runs photo by photo and the result report is served (server).
  In plain words: The bulk job runs photo by photo and the result report is served (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/presenters/job_report_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-004
@subtask  ST-TEN03-004-BE-07
@contract C-TEN03-04
"""

class JobReportPresenter:
    """
    @class JobReportPresenter
    @story US-TEN03-004
    @subtask ST-TEN03-004-BE-07
    @contract C-TEN03-04
    @owasp A02 AC-SEC-TEN-10-10
    In plain words: The bulk job runs photo by photo and the result report is served (server).
    @dependencies none
    Class RTM: US-TEN03-004 | ST-TEN03-004-BE-07 | C-TEN03-04 | A02 AC-SEC-TEN-10-10
    """

    def present(self):
        """
        @method JobReportPresenter.present
        @story US-TEN03-004
        """
        # TODO: The report holds only id, name, result and reason and carries no-store headers
        raise NotImplementedError

