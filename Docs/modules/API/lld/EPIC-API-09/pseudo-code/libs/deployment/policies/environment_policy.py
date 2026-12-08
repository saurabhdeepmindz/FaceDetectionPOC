"""
@file     libs/deployment/policies/environment_policy.py
@module   Access control
@description
  EnvironmentPolicy assert_no_live_data. Reads environments.yml; refuses a live key or a live tenant in local and staging; the guard of tests/data/seed_test_data.py (test or staging only) is kept.
  In plain words: EnvironmentPolicy assert_no_live_data. Reads environments.yml; refuses a live key or a live tenant in local and staging; the guard of tests/data/seed_test_data.py (test or staging only) is kept. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/libs/deployment/policies/environment_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-013
@subtask  ST-API09-013-BE-02
"""

class EnvironmentPolicy:
    """
    @class EnvironmentPolicy
    @story US-API09-013
    @subtask ST-API09-013-BE-02
    @owasp A05 AC-SEC-API-09-16
    In plain words: EnvironmentPolicy assert_no_live_data. Reads environments.yml; refuses a live key or a live tenant in local and staging; the guard of tests/data/seed_test_data.py (test or staging only) is kept.
    @dependencies none
    Class RTM: US-API09-013 | ST-API09-013-BE-02 | no contract | A05 AC-SEC-API-09-16
    """

    def run(self):
        """
        @method EnvironmentPolicy.run
        @story US-API09-013
        """
        # TODO: Test and preview environments hold only synthetic or agreed test data; no live key or tenant
        raise NotImplementedError

