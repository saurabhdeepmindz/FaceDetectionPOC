"""
@file     tests/security/test_no_secret_in_repo.py
@module   Access control
@description
  test_env_example_holds_names_only. Runs the secrets-scan gate of EPIC-SEC-01 and the name-only check.
  In plain words: test_env_example_holds_names_only. Runs the secrets-scan gate of EPIC-SEC-01 and the name-only check. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/tests/security/test_no_secret_in_repo.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-013
@subtask  ST-API08-013-BE-06
"""

class TestNoSecretInRepo:
    """
    @class TestNoSecretInRepo
    @story US-API08-013
    @subtask ST-API08-013-BE-06
    @owasp A05 AC-SEC-API-08-13
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_repo_images_fixtures_logs_hold_no_secret(self):
        """
        @tc TC-API08-013-S01
        @story US-API08-013
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

