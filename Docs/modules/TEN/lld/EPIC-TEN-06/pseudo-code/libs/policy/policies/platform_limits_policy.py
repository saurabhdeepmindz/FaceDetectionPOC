"""
@file     libs/policy/policies/platform_limits_policy.py
@module   Access control
@description
  Check every value against the range the platform allows.
  In plain words: Check every value against the range the platform allows. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/libs/policy/policies/platform_limits_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-003
@subtask  ST-TEN06-003-BE-05
@contract C-TEN06-04
"""

class PlatformLimitsPolicy:
    """
    @class PlatformLimitsPolicy
    @story US-TEN06-003
    @subtask ST-TEN06-003-BE-05
    @contract C-TEN06-04
    @owasp A04 AC-SEC-TEN-13-08
    In plain words: Check every value against the range the platform allows.
    @dependencies PolicyRanges
    Class RTM: US-TEN06-003 | ST-TEN06-003-BE-05 | C-TEN06-04 | A04 AC-SEC-TEN-13-08
    """

    def check(self):
        """
        @method PlatformLimitsPolicy.check
        @story US-TEN06-003
        """
        # TODO: step 1: See slice B.
        # TODO: step 1: 1 For each of the four values test min <= value <= max. 2 Collect violations (field, value, min, max). 3 Return inside, or the list. (uses `PolicyRanges`)
        raise NotImplementedError

