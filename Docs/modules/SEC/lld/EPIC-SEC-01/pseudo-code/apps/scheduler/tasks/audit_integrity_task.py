"""
@file     apps/scheduler/tasks/audit_integrity_task.py
@module   Audit and logging
@description
  nightly purge;  nightly chain check (raises the alert counter);  on demand.
  In plain words: nightly purge;  nightly chain check (raises the alert counter);  on demand. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/scheduler/tasks/audit_integrity_task.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-07
"""

class AuditIntegrityTask:
    """
    @class AuditIntegrityTask
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-07
    In plain words: nightly purge;  nightly chain check (raises the alert counter);  on demand.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-07 | no contract
    """

    def run(self):
        """
        @method AuditIntegrityTask.run
        @story US-SEC01-018
        """
        # TODO: step 1: Nightly: verify the last day for every tenant; a break raises the alert counter (uses `AuditVerifyService`, `MetricsService`)
        raise NotImplementedError

