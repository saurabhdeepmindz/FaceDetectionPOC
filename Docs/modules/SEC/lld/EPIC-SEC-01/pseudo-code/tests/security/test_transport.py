"""
@file     tests/security/test_transport.py
@module   Configuration and delivery
@description
  encryption at rest on, key in key service, TLS minimum, AES-256 named (B-9).
  In plain words: encryption at rest on, key in key service, TLS minimum, AES-256 named (B-9). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_transport.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-04
"""

class InfrastructureEvidenceCheck:
    """
    @class InfrastructureEvidenceCheck
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-04
    @owasp A02 AC-SEC-PLT-06
    In plain words: encryption at rest on, key in key service, TLS minimum, AES-256 named (B-9).
    @dependencies none
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-04 | no contract | A02 AC-SEC-PLT-06
    """

    def run(self):
        """
        @method InfrastructureEvidenceCheck.run
        @story US-SEC01-020
        """
        # TODO: Encryption at rest is on and keys sit in a key service (evidence check)
        raise NotImplementedError

class TestTransport:
    """
    @class TestTransport
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def verify(self, evidence):
        """
        @tc TC-SEC01-020-S01
        @story US-SEC01-020
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

