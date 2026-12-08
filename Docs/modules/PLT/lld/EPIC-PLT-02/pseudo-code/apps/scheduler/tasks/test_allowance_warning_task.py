"""
@file     apps/scheduler/tasks/test_allowance_warning_task.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/scheduler/tasks/test_allowance_warning_task.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-12
"""

class TestAllowanceWarningTask:
    """
    @class TestAllowanceWarningTask
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-12
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_warns_once_per_month(self):
        """
        @tc TC-PLT02-008-J01
        @story US-PLT02-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_resets_next_month(self):
        """
        @tc TC-PLT02-008-J02
        @story US-PLT02-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_only_that_tenants_admins(self):
        """
        @tc TC-PLT02-008-J01
        @story US-PLT02-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_lowered_allowance_warns_next_run(self):
        """
        @tc TC-PLT02-008-J02
        @story US-PLT02-008
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

