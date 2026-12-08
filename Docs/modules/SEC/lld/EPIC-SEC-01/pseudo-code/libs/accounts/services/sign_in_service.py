"""
@file     libs/accounts/services/sign_in_service.py
@module   Session and credentials
@description
  Session and credentials: sign-in rate limit with one message, and second factor.
  In plain words: Session and credentials: sign-in rate limit with one message, and second factor. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/sign_in_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-016, US-SEC01-014, US-SEC01-015
@subtask  ST-SEC01-016-BE-06
"""

class SignInService:
    """
    @class SignInService
    @story US-SEC01-016, US-SEC01-014, US-SEC01-015
    @subtask ST-SEC01-016-BE-06
    @owasp A07 AC-SEC-PLT-39
    In plain words: Session and credentials: sign-in rate limit with one message, and second factor.
    @dependencies AccountLockPolicy, AuditService.record, ChallengeCacheService.put, ChallengeCacheService.take, MetricsService.count_failed_sign_in, MfaRequirementPolicy.is_required, MfaService.verify, PasswordHashService.verify, RateLimitService.hit, SessionService.create
    Class RTM: US-SEC01-016, US-SEC01-014, US-SEC01-015 | ST-SEC01-016-BE-06 | no contract | A07 AC-SEC-PLT-39
    """

    def sign_in(self, username, password, client):
        """
        @method SignInService.sign_in
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        """
        # TODO: step 1: Count the attempt per client and per user name; over the limit refuse (fail closed) (uses `RateLimitService.hit`)
        # TODO: step 2: Find the user; when unknown, run a dummy hash check so the time is the same (uses `PasswordHashService.verify`)
        # TODO: step 3: Locked or wrong password: register the failure, count `failed_count`, answer with the one message (uses `AccountLockPolicy`, `MetricsService.count_failed_sign_in`)
        # TODO: step 4: Role needs a second proof: store a challenge (5 minutes, one use) and return its id; otherwise create the session (uses `MfaRequirementPolicy.is_required`, `ChallengeCacheService.put`)
        # TODO: step 5: Audit entry for success or failure (uses `AuditService.record`)
        raise NotImplementedError

    def complete_mfa(self, challenge_id, code, client):
        """
        @method SignInService.complete_mfa
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        """
        # TODO: step 1: Take the challenge (read and delete in one step) (uses `ChallengeCacheService.take`)
        # TODO: step 2: Verify the code; refuse a time step already used (uses `MfaService.verify`)
        # TODO: step 3: Issue a new session value; any earlier one for the browser no longer works (uses `SessionService.create`)
        raise NotImplementedError

    def sign_out(self, session_id):
        """
        @method SignInService.sign_out
        @story US-SEC01-016, US-SEC01-014, US-SEC01-015
        """
        # TODO: Rate limit on sign-in and reset; one answer for unknown, wrong or locked account
        raise NotImplementedError

