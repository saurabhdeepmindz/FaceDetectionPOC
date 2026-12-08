"""
@file     libs/accounts/services/session_service.py
@module   Session and credentials
@description
  Session and credentials: session life, refresh rotation and cookies.
  In plain words: Session and credentials: session life, refresh rotation and cookies. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/session_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-015, US-SEC01-001
@subtask  ST-SEC01-015-BE-03
"""

class SessionService:
    """
    @class SessionService
    @story US-SEC01-015, US-SEC01-001
    @subtask ST-SEC01-015-BE-03
    @owasp A07 AC-SEC-PLT-38
    In plain words: Session and credentials: session life, refresh rotation and cookies.
    @dependencies SecureTokenService, SessionRepository.insert, SessionRepository.revoke, SessionRepository.rotate, SessionTimePolicy, SessionTimePolicy.is_refresh_expired
    Class RTM: US-SEC01-015, US-SEC01-001 | ST-SEC01-015-BE-03 | no contract | A07 AC-SEC-PLT-38
    """

    def create(self, user, client):
        """
        @method SessionService.create
        @story US-SEC01-015, US-SEC01-001
        """
        # TODO: step 1: Two new random values (access, refresh); store hashes and the three expiry times (uses `SecureTokenService`, `SessionRepository.insert`)
        raise NotImplementedError

    def validate(self, access_token):
        """
        @method SessionService.validate
        @story US-SEC01-015, US-SEC01-001
        """
        # TODO: step 1: Apply idle (15 minutes) and token age (15 minutes); update `last_seen` (uses `SessionTimePolicy`)
        raise NotImplementedError

    def rotate(self, refresh_token):
        """
        @method SessionService.rotate
        @story US-SEC01-015, US-SEC01-001
        """
        # TODO: step 1: Refuse when the refresh value is older than 8 hours since sign-in (uses `SessionTimePolicy.is_refresh_expired`)
        # TODO: step 2: Replace the refresh value with a new one; keep the old hash as `previous_refresh_hash` (uses `SessionRepository.rotate`)
        # TODO: step 3: If the previous value is used again, end the whole session (uses `SessionRepository.revoke`)
        raise NotImplementedError

    def revoke(self, session_id):
        """
        @method SessionService.revoke
        @story US-SEC01-015, US-SEC01-001
        """
        # TODO: step 1: Sign-out ends the session on the server; later calls are refused (uses `SessionRepository.revoke`)
        raise NotImplementedError

