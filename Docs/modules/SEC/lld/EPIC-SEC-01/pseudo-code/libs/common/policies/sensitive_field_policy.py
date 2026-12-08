"""
@file     libs/common/policies/sensitive_field_policy.py
@module   Audit and logging
@description
  (drop or mask, nested).
  In plain words: (drop or mask, nested). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/sensitive_field_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-01
"""

class SensitiveFieldPolicy:
    """
    @class SensitiveFieldPolicy
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-01
    @owasp A02 AC-SEC-PLT-09
    In plain words: (drop or mask, nested).
    @dependencies none
    Class RTM: US-SEC01-017 | ST-SEC01-017-BE-01 | no contract | A02 AC-SEC-PLT-09
    """

    def is_sensitive(self, name):
        """
        @method SensitiveFieldPolicy.is_sensitive
        @story US-SEC01-017
        """
        # TODO: Sensitive fields masked or left out of replies and log lines
        raise NotImplementedError

    def mask(self, value):
        """
        @method SensitiveFieldPolicy.mask
        @story US-SEC01-017
        """
        # TODO: Sensitive fields masked or left out of replies and log lines
        raise NotImplementedError

    def strip(self, mapping):
        """
        @method SensitiveFieldPolicy.strip
        @story US-SEC01-017
        """
        # TODO: step 1: Drop or mask, at any depth, every field named in `SENSITIVE_FIELDS` (face template, API key secret, password hash, second-factor secret, session and refresh values, employee id with name in logs)
        raise NotImplementedError

