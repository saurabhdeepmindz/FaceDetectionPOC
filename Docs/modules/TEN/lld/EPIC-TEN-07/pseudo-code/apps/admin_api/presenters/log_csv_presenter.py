"""
@file     apps/admin_api/presenters/log_csv_presenter.py
@module   Session and credentials
@description
  Export the filtered log as CSV.
  In plain words: Export the filtered log as CSV. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/apps/admin_api/presenters/log_csv_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-004
@subtask  ST-TEN07-004-BE-04
@contract C-TEN07-03
"""

class LogCsvPresenter:
    """
    @class LogCsvPresenter
    @story US-TEN07-004
    @subtask ST-TEN07-004-BE-04
    @contract C-TEN07-03
    @owasp A02 AC-SEC-TEN-14-13
    @owasp A03 AC-SEC-TEN-14-09
    In plain words: Export the filtered log as CSV.
    @dependencies none
    Class RTM: US-TEN07-004 | ST-TEN07-004-BE-04 | C-TEN07-03 | A02 AC-SEC-TEN-14-13; A03 AC-SEC-TEN-14-09
    """

    def header_row(self):
        """
        @method LogCsvPresenter.header_row
        @story US-TEN07-004
        """
        # TODO: CSV reply tells browsers and proxies not to store it
        raise NotImplementedError

    def data_row(self):
        """
        @method LogCsvPresenter.data_row
        @story US-TEN07-004
        """
        # TODO: CSV reply tells browsers and proxies not to store it
        raise NotImplementedError

    def neutralise(self):
        """
        @method LogCsvPresenter.neutralise
        @story US-TEN07-004
        """
        # TODO: CSV reply tells browsers and proxies not to store it
        raise NotImplementedError

    def response_headers(self):
        """
        @method LogCsvPresenter.response_headers
        @story US-TEN07-004
        """
        # TODO: CSV reply tells browsers and proxies not to store it
        raise NotImplementedError

