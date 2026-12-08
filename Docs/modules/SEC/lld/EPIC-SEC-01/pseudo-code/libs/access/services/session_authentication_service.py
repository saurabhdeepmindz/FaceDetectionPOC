"""
@file     libs/access/services/session_authentication_service.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/session_authentication_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-04
"""

class SessionAuthenticationService:
    """
    @class SessionAuthenticationService
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-04
    @owasp A01 AC-SEC-PLT-23
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies Principal, SessionService.validate, SessionTimePolicy, UserRepository.get
    Class RTM: US-SEC01-001, US-SEC01-015 | ST-SEC01-001-BE-04 | no contract | A01 AC-SEC-PLT-23
    """

    def authenticate(self, access_token):
        """
        @method SessionAuthenticationService.authenticate
        @story US-SEC01-001, US-SEC01-015
        """
        # TODO: step 1: Hash the cookie value, load the session (uses `SessionService.validate`)
        # TODO: step 2: Refuse when idle over 15 minutes, token older than 15 minutes, or revoked (uses `SessionTimePolicy`)
        # TODO: step 3: Read the user and the role from the database on every request (a role change applies at once; a locked user is refused) (uses `UserRepository.get`)
        # TODO: step 4: Return `Principal(kind=user, role, tenant_id)` (uses `Principal`)
        raise NotImplementedError

