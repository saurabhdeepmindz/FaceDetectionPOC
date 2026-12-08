"""
@file     libs/access/services/api_key_authentication_service.py
@module   Front-end shared pieces
@description
  Test keys: sample data only, not counted, marked as test.
  In plain words: Test keys: sample data only, not counted, marked as test. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/access/services/api_key_authentication_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-008
@subtask  ST-API05-008-BE-01
@contract C-API05-08, C-TEN-07, C-TEN07-04
"""

class ApiKeyAuthenticationService:
    """
    @class ApiKeyAuthenticationService
    @story US-API05-008
    @subtask ST-API05-008-BE-01
    @contract C-API05-08, C-TEN-07, C-TEN07-04
    @owasp A01 AC-SEC-API-05-01
    @owasp A04 AC-SEC-API-05-13
    In plain words: Test keys: sample data only, not counted, marked as test.
    @dependencies none
    Class RTM: US-API05-008 | ST-API05-008-BE-01 | C-API05-08, C-TEN-07, C-TEN07-04 | A01 AC-SEC-API-05-01; A04 AC-SEC-API-05-13
    """

    def authenticate(self):
        """
        @method ApiKeyAuthenticationService.authenticate
        @story US-API05-008
        """
        # TODO: step 1: As in slice B, plus: set `is_test` in the key context from the tenant's sandbox flag (not from the key text).
        raise NotImplementedError

