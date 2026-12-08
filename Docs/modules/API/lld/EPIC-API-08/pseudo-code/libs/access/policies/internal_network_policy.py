"""
@file     libs/access/policies/internal_network_policy.py
@module   Access control
@description
  InternalNetworkPolicy is_internal. Suggested: caller address inside the list METRICS_ALLOWED_CIDRS of the settings (TBD-API08-B09).
  In plain words: InternalNetworkPolicy is_internal. Suggested: caller address inside the list METRICS_ALLOWED_CIDRS of the settings (TBD-API08-B09). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/access/policies/internal_network_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-05
@contract C-API08-03
"""

class InternalNetworkPolicy:
    """
    @class InternalNetworkPolicy
    @story US-API08-001
    @subtask ST-API08-001-BE-05
    @contract C-API08-03
    @owasp A01 AC-SEC-API-08-07
    In plain words: InternalNetworkPolicy is_internal. Suggested: caller address inside the list METRICS_ALLOWED_CIDRS of the settings (TBD-API08-B09).
    @dependencies none
    Class RTM: US-API08-001 | ST-API08-001-BE-05 | C-API08-03 | A01 AC-SEC-API-08-07
    """

    def run(self):
        """
        @method InternalNetworkPolicy.run
        @story US-API08-001
        """
        # TODO: `/metrics` is refused outside the platform network
        raise NotImplementedError

