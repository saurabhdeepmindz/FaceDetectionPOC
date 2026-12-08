"""
@file     apps/admin_api/presenters/api_key_presenter.py
@module   Access control
@description
  List the tenant's API keys (server).
  In plain words: List the tenant's API keys (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/admin_api/presenters/api_key_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-13
@contract C-TEN05-01
"""

class ApiKeyPresenter:
    """
    @class ApiKeyPresenter
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-13
    @contract C-TEN05-01
    @owasp A02 AC-SEC-TEN-12-06
    In plain words: List the tenant's API keys (server).
    @dependencies none
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-13 | C-TEN05-01 | A02 AC-SEC-TEN-12-06
    """

    def present_list(self):
        """
        @method ApiKeyPresenter.present_list
        @story US-TEN05-001
        """
        # TODO: The reply that carries the secret is `no-store`; the secret is sent over secure transport only
        raise NotImplementedError

class ApiKeyPresenter:
    """
    @class ApiKeyPresenter
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-11
    @contract C-TEN05-02
    @owasp A02 AC-SEC-TEN-12-06
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-11 | C-TEN05-02 | A02 AC-SEC-TEN-12-06
    """

    def present_created(self):
        """
        @method ApiKeyPresenter.present_created
        @story US-TEN05-002
        """
        # TODO: The reply that carries the secret is `no-store`; the secret is sent over secure transport only
        raise NotImplementedError

class ApiKeyPresenter:
    """
    @class ApiKeyPresenter
    @story US-TEN05-003
    @subtask ST-TEN05-003-BE-06
    @contract C-TEN05-03
    @owasp A02 AC-SEC-TEN-12-06
    In plain words: Revoke an API key at once (server).
    @dependencies none
    Class RTM: US-TEN05-003 | ST-TEN05-003-BE-06 | C-TEN05-03 | A02 AC-SEC-TEN-12-06
    """

    def present_revoked(self):
        """
        @method ApiKeyPresenter.present_revoked
        @story US-TEN05-003
        """
        # TODO: The reply that carries the secret is `no-store`; the secret is sent over secure transport only
        raise NotImplementedError

