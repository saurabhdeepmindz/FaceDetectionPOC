"""
@file     apps/admin_api/presenters/usage/usage_presenter.py
@module   Session and credentials
@description
  .present_overview; .csv_headers.
  In plain words: .present_overview; .csv_headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/apps/admin_api/presenters/usage/usage_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-09
@contract C-PLT03-01
"""

class UsagePresenter:
    """
    @class UsagePresenter
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-09
    @contract C-PLT03-01
    @owasp A02 AC-SEC-PLT-02-02
    In plain words: .present_overview; .csv_headers.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-09 | C-PLT03-01 | A02 AC-SEC-PLT-02-02
    """

    def present_report(self):
        """
        @method UsagePresenter.present_report
        @story US-PLT03-003
        """
        # TODO: Overview reply holds tenant names, codes and counts only (presenter whitelist)
        raise NotImplementedError

