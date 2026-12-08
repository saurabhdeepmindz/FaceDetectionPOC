"""
@file     libs/access/policies/public_route_policy.py
@module   Access control
@description
  the five public routes are one constant.
  In plain words: the five public routes are one constant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/public_route_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-02
"""

class PublicRoutePolicy:
    """
    @class PublicRoutePolicy
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-02
    In plain words: the five public routes are one constant.
    @dependencies none
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-02 | no contract
    """

    def is_public(self, method, path):
        """
        @method PublicRoutePolicy.is_public
        @story US-SEC01-001
        """
        # TODO: steps of PublicRoutePolicy.is_public as the LLD slice describes them
        raise NotImplementedError

