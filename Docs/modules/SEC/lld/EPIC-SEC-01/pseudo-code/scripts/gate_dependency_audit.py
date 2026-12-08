"""
@file     scripts/gate_dependency_audit.py
@module   Configuration and delivery
@description
  pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason.
  In plain words: pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_dependency_audit.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-02
"""

class DependencyAuditGate:
    """
    @class DependencyAuditGate
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-02
    @owasp A06 AC-SEC-PLT-31
    In plain words: pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason.
    @dependencies GateResult
    Class RTM: US-SEC01-023 | ST-SEC01-023-BE-02 | no contract | A06 AC-SEC-PLT-31
    """

    def run(self):
        """
        @method DependencyAuditGate.run
        @story US-SEC01-023
        """
        # TODO: step 1: Run `pip-audit` and `npm audit`; a critical or high finding with a fix stops the build; one without a fix is written to the report with its reason (uses `GateResult`)
        raise NotImplementedError

