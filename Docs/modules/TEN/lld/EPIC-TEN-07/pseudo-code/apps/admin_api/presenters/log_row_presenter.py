"""
@file     apps/admin_api/presenters/log_row_presenter.py
@module   Input handling
@description
  Read and filter the tenant's log (console route).
  In plain words: Read and filter the tenant's log (console route). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/apps/admin_api/presenters/log_row_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-002
@subtask  ST-TEN07-002-BE-12
@contract C-TEN07-01
"""

class LogRowPresenter:
    """
    @class LogRowPresenter
    @story US-TEN07-002
    @subtask ST-TEN07-002-BE-12
    @contract C-TEN07-01
    @owasp A02 AC-SEC-TEN-14-12
    In plain words: Read and filter the tenant's log (console route).
    @dependencies none
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-12 | C-TEN07-01 | A02 AC-SEC-TEN-14-12
    """

    def present_page(self):
        """
        @method LogRowPresenter.present_page
        @story US-TEN07-002
        """
        # TODO: Reply shapes carry only the allowed fields
        raise NotImplementedError

class LogRowPresenter:
    """
    @class LogRowPresenter
    @story US-TEN07-003
    @subtask ST-TEN07-003-BE-04
    @contract C-TEN07-02
    @owasp A02 AC-SEC-TEN-14-12
    In plain words: Detail of one check: scores and time by step.
    @dependencies none
    Class RTM: US-TEN07-003 | ST-TEN07-003-BE-04 | C-TEN07-02 | A02 AC-SEC-TEN-14-12
    """

    def present_detail(self):
        """
        @method LogRowPresenter.present_detail
        @story US-TEN07-003
        """
        # TODO: Reply shapes carry only the allowed fields
        raise NotImplementedError

