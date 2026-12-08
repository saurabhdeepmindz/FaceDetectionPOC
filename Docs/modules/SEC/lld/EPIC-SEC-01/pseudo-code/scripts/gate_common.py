"""
@file     scripts/gate_common.py
@module   Configuration and delivery
@description
  runs the secrets scan on the repository, built images, fixtures and logs.
  In plain words: runs the secrets scan on the repository, built images, fixtures and logs. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_common.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-01
"""

class GateResult:
    """
    @class GateResult
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    In plain words: part of runs the secrets scan on the repository, built images, fixtures and logs.
    @dependencies none
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-01 | no contract
    """

    def run(self, paths):
        """
        @method GateResult.run
        @story US-SEC01-023
        """
        # TODO: steps of GateResult.run as the LLD slice describes them
        raise NotImplementedError

class SecretsScanGate:
    """
    @class SecretsScanGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    @owasp A02 AC-SEC-PLT-08
    In plain words: part of runs the secrets scan on the repository, built images, fixtures and logs.
    @dependencies none
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-01 | no contract | A02 AC-SEC-PLT-08
    """

    def run(self):
        """
        @method SecretsScanGate.run
        @story US-SEC01-023
        """
        # TODO: No secret in repository, images, fixtures or logs
        raise NotImplementedError

