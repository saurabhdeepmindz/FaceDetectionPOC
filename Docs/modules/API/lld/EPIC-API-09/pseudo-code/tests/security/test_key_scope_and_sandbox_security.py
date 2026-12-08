"""
@file     tests/security/test_key_scope_and_sandbox_security.py
@module   Security test set
@description
  Key scope and test keys are enforced.
  In plain words: Key scope and test keys are enforced. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/test_key_scope_and_sandbox_security.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-007
@subtask  ST-API09-007-BE-03
"""

class TestKeyScopeAndSandboxSecurity:
    """
    @class TestKeyScopeAndSandboxSecurity
    @story US-API09-007
    @subtask ST-API09-007-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_device_key_on_key_management_forbidden_and_logged(self):
        """
        @tc TC-API09-007-S01
        @story US-API09-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_test_key_never_reaches_live_data(self):
        """
        @tc TC-API09-007-S02
        @story US-API09-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

