"""
@file     libs/deployment/policies/release_gate_policy.py
@module   Access control
@description
  ReleaseGatePolicy decide. decide(findings) returns stop or pass; critical or high with a fix stops; a missing report stops.
  In plain words: ReleaseGatePolicy decide. decide(findings) returns stop or pass; critical or high with a fix stops; a missing report stops. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/deployment/policies/release_gate_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-012
@subtask  ST-API09-012-BE-01
"""

class ReleaseGatePolicy:
    """
    @class ReleaseGatePolicy
    @story US-API09-012
    @subtask ST-API09-012-BE-01
    @owasp A06 AC-SEC-API-09-13
    In plain words: ReleaseGatePolicy decide. decide(findings) returns stop or pass; critical or high with a fix stops; a missing report stops.
    @dependencies none
    Class RTM: US-API09-012 | ST-API09-012-BE-01 | no contract | A06 AC-SEC-API-09-13
    """

    def run(self):
        """
        @method ReleaseGatePolicy.run
        @story US-API09-012
        """
        # TODO: A critical or high finding with a fix stops the release; a bill of materials exists per release
        raise NotImplementedError

