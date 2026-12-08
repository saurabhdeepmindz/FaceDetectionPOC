"""
@file     apps/admin_api/presenters/user_presenter.py
@module   Access control
@description
  present_invitation (no secret, no link, no-store) [security].
  In plain words: present_invitation (no secret, no link, no-store) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/apps/admin_api/presenters/user_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-001
@subtask  ST-TEN09-001-BE-05
@contract C-TEN09-01
"""

class UserPresenter:
    """
    @class UserPresenter
    @story US-TEN09-001
    @subtask ST-TEN09-001-BE-05
    @contract C-TEN09-01
    @owasp A02 AC-SEC-TEN-16-14
    In plain words: present_invitation (no secret, no link, no-store) [security].
    @dependencies none
    Class RTM: US-TEN09-001 | ST-TEN09-001-BE-05 | C-TEN09-01 | A02 AC-SEC-TEN-16-14
    """

    def present_list(self):
        """
        @method UserPresenter.present_list
        @story US-TEN09-001
        """
        # TODO: No password, hash, second-factor secret, invitation link or token in any reply or log; no-store on the list
        raise NotImplementedError

