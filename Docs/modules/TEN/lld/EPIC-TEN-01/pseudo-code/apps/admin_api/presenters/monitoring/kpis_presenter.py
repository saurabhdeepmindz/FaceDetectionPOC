"""
@file     apps/admin_api/presenters/monitoring/kpis_presenter.py
@module   Session and credentials
@description
  .present_series; .csv_headers.
  In plain words: .present_series; .csv_headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/apps/admin_api/presenters/monitoring/kpis_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-11
@contract C-TEN01-03
"""

class KpisPresenter:
    """
    @class KpisPresenter
    @story US-TEN01-003
    @subtask ST-TEN01-003-BE-11
    @contract C-TEN01-03
    @owasp A02 AC-SEC-TEN-03-06
    In plain words: .present_series; .csv_headers.
    @dependencies none
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-11 | C-TEN01-03 | A02 AC-SEC-TEN-03-06
    """

    def present_kpis(self):
        """
        @method KpisPresenter.present_kpis
        @story US-TEN01-003
        """
        # TODO: Every reply, CSV and roll-up row holds only counts, shares and times; no image, template or employee name
        raise NotImplementedError

