"""
@file     libs/telemetry/services/check_rollup_service.py
@module   Access control
@description
  Check log is rolled up every minute and feeds the dashboard.
  In plain words: Check log is rolled up every minute and feeds the dashboard. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/services/check_rollup_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-006
@subtask  ST-TEN01-006-BE-08
"""

class CheckRollupService:
    """
    @class CheckRollupService
    @story US-TEN01-006
    @subtask ST-TEN01-006-BE-08
    In plain words: Check log is rolled up every minute and feeds the dashboard.
    @dependencies none
    Class RTM: US-TEN01-006 | ST-TEN01-006-BE-08 | no contract
    """

    def roll_up(self):
        """
        @method CheckRollupService.roll_up
        @story US-TEN01-006
        """
        # TODO: step 1: Read the last good complete_up_to (uses CheckRollupStateRepository.read)
        # TODO: step 2: Read log rows after it, already grouped by hour, gate, endpoint, outcome, reason, tier, with counts and latency histogram (uses CheckLogReaderPort.read_since)
        # TODO: step 3: Upsert the hourly rows (add to the hour that is still open) (uses DatabaseCheckRollupRepository.upsert_hours)
        # TODO: step 4: Write the new complete_up_to in the same transaction (uses CheckRollupStateRepository.write)
        # TODO: step 5: A new reason code appears as its own row without a code change
        # TODO: step 6: rebuild: delete and recompute the hours of a range from the log in one transaction (uses CheckRollupService.rebuild)
        raise NotImplementedError

    def rebuild(self):
        """
        @method CheckRollupService.rebuild
        @story US-TEN01-006
        """
        # TODO: steps of CheckRollupService.rebuild as the LLD slice describes them
        raise NotImplementedError

