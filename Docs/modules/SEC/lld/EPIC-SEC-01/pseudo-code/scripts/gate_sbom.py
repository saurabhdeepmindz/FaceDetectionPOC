"""
@file     scripts/gate_sbom.py
@module   Configuration and delivery
@description
  writes the component list (direct and indirect, with versions) to.
  In plain words: writes the component list (direct and indirect, with versions) to. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_sbom.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-04
"""

class SbomGate:
    """
    @class SbomGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-04
    @owasp A06 AC-SEC-PLT-33
    In plain words: writes the component list (direct and indirect, with versions) to.
    @dependencies cyclonedx-bom
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-04 | no contract | A06 AC-SEC-PLT-33
    """

    def run(self, release):
        """
        @method SbomGate.run
        @story US-SEC01-023
        """
        # TODO: step 1: Write `bom.json` for back end and console under `build/sbom/<release>/` (uses `cyclonedx-bom`)
        raise NotImplementedError

