"""
@file     libs/presence_gate/policies/presence_ranges_policy.py
@module   Audit and logging
@description
  Protect gate-limit changes: platform range, roles and audit.
  In plain words: Protect gate-limit changes: platform range, roles and audit. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/policies/presence_ranges_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-004
@subtask  ST-API04-004-BE-01
@contract C-API04-04
"""

class PresenceRangesPolicy:
    """
    @class PresenceRangesPolicy
    @story US-API04-004
    @subtask ST-API04-004-BE-01
    @contract C-API04-04
    @owasp A04 AC-SEC-API-04-11
    In plain words: Protect gate-limit changes: platform range, roles and audit.
    @dependencies none
    Class RTM: US-API04-004 | ST-API04-004-BE-01 | C-API04-04 | A04 AC-SEC-API-04-11
    """

    def ranges(self):
        """
        @method PresenceRangesPolicy.ranges
        @story US-API04-004
        """
        # TODO: A gate limit outside the platform range is refused with the field named; the old value stays
        raise NotImplementedError

    def validate(self):
        """
        @method PresenceRangesPolicy.validate
        @story US-API04-004
        """
        # TODO: step 1: For each given field check type and the platform range of `ranges()`. (uses `PresenceRangesPolicy.ranges`)
        # TODO: step 2: Control (A04, AC-SEC-API-04-11): a value outside the range, for example face height 0 %, becomes a violation that names the field and the range; nothing is saved. (uses `PresenceRangesPolicy.ranges`)
        # TODO: step 3: Return the list of violations (empty when good). (uses `PresenceRangesPolicy.ranges`)
        raise NotImplementedError

    def diff(self):
        """
        @method PresenceRangesPolicy.diff
        @story US-API04-004
        """
        # TODO: step 1: Compare the old and new values field by field.
        # TODO: step 2: Return one entry per changed field: field, old value, new value.
        raise NotImplementedError

