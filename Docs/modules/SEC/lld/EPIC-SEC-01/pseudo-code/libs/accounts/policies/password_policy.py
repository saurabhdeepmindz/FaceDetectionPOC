"""
@file     libs/accounts/policies/password_policy.py
@module   Session and credentials
@description
  (12 characters, last 5);  over the bundled list.
  In plain words: (12 characters, last 5);  over the bundled list. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/password_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-04
"""

class PasswordPolicy:
    """
    @class PasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-37
    In plain words: part of (12 characters, last 5);  over the bundled list.
    @dependencies CommonPasswordPolicy.is_common, PasswordHistoryRepository.last_hashes
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-04 | no contract | A07 AC-SEC-PLT-37
    """

    def check(self, new_password, history_hashes, username):
        """
        @method PasswordPolicy.check
        @story US-SEC01-014
        """
        # TODO: step 1: At least 12 characters; not equal to the user name; not one of the last 5 hashes (uses `PasswordHistoryRepository.last_hashes`)
        # TODO: step 2: Not on the common list; the refusal states the rule (uses `CommonPasswordPolicy.is_common`)
        raise NotImplementedError

    def is_common(self, password):
        """
        @method PasswordPolicy.is_common
        @story US-SEC01-014
        """
        # TODO: Password of 12 characters, not one of the last 5
        raise NotImplementedError

class CommonPasswordPolicy:
    """
    @class CommonPasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-41
    In plain words: part of (12 characters, last 5);  over the bundled list.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-04 | no contract | A07 AC-SEC-PLT-41
    """

    def run(self):
        """
        @method CommonPasswordPolicy.run
        @story US-SEC01-014
        """
        # TODO: Common and breached passwords refused
        raise NotImplementedError

