"""
@file     apps/admin_api/middleware/test_origin_allow_list_middleware.py
@module   Configuration and delivery
@description
  refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).
  In plain words: refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/middleware/test_origin_allow_list_middleware.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-021, US-SEC01-015
@subtask  ST-SEC01-021-BE-03
"""

class TestOriginAllowListMiddleware:
    """
    @class TestOriginAllowListMiddleware
    @story US-SEC01-021, US-SEC01-015
    @subtask ST-SEC01-021-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_021_s03(self):
        """
        @tc TC-SEC01-021-S03
        @story US-SEC01-021, US-SEC01-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

