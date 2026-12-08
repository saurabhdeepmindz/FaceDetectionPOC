"""
@file     tests/security/test_production_profile.py
@module   Configuration and delivery
@description
  non-root user, no  permission.
  In plain words: non-root user, no  permission. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_production_profile.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-022
@subtask  ST-SEC01-022-BE-03
"""

class ContainerSettingsCheck:
    """
    @class ContainerSettingsCheck
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-03
    @owasp A05 AC-SEC-PLT-30
    In plain words: non-root user, no  permission.
    @dependencies none
    Class RTM: US-SEC01-022 | ST-SEC01-022-BE-03 | no contract | A05 AC-SEC-PLT-30
    """

    def run(self):
        """
        @method ContainerSettingsCheck.run
        @story US-SEC01-022
        """
        # TODO: Container runs as a non-root user; no wildcard cloud permission
        raise NotImplementedError

class TestProductionProfile:
    """
    @class TestProductionProfile
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def verify(self, dockerfile, policy_files):
        """
        @tc TC-SEC01-022-S01
        @story US-SEC01-022
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

