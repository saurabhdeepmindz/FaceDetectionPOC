"""
@file     tests/api/test_allowance_api.py
@module   Session and credentials
@description
  A tenant that has used its whole monthly allowance is refused.
  In plain words: A tenant that has used its whole monthly allowance is refused. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/tests/api/test_allowance_api.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-006
@subtask  ST-PLT02-006-BE-04
"""

class TestAllowanceApi:
    """
    @class TestAllowanceApi
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-04
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_refused_when_used_up_in_stop_mode(self):
        """
        @tc TC-PLT02-006-P01
        @story US-PLT02-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_warn_mode_lets_check_pass(self):
        """
        @tc TC-PLT02-006-P01
        @story US-PLT02-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_lowered_allowance_refuses_next(self):
        """
        @tc TC-PLT02-006-P01
        @story US-PLT02-006
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

