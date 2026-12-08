"""
@file     libs/database/services/unit_of_work_service.py
@module   Input handling
@description
  one transaction, rollback on any error;  for forced-failure tests.
  In plain words: one transaction, rollback on any error;  for forced-failure tests. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/unit_of_work_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-03
"""

class UnitOfWorkService:
    """
    @class UnitOfWorkService
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    @owasp A04 AC-SEC-PLT-24
    In plain words: part of one transaction, rollback on any error;  for forced-failure tests.
    @dependencies FailAtStepFake, PayloadTooLargeException, TenantContextService.bind
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-03 | no contract | A04 AC-SEC-PLT-24
    """

    def run(self, scope, steps):
        """
        @method UnitOfWorkService.run
        @story US-SEC01-010
        """
        # TODO: step 1: Bind the tenant, open one transaction, run the steps in order (uses `TenantContextService.bind`)
        # TODO: step 2: Any error rolls back every earlier write and raises the standard error (uses `FailAtStepFake` in tests)
        # TODO: step 1: Refuse a `Content-Length` above the cap before reading; count streamed bytes; cap decompressed gzip output (uses `PayloadTooLargeException`)
        raise NotImplementedError

class FailAtStepFake:
    """
    @class FailAtStepFake
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-03
    In plain words: part of one transaction, rollback on any error;  for forced-failure tests.
    @dependencies none
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-03 | no contract
    """

    def fail_at(self, n):
        """
        @method FailAtStepFake.fail_at
        @story US-SEC01-010
        """
        # TODO: steps of FailAtStepFake.fail_at as the LLD slice describes them
        raise NotImplementedError

