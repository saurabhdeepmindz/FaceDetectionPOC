"""
@file     scripts/gate_static_rules.py
@module   Input handling
@description
  Input handling: hostile text, line breaks and operating-system commands.
  In plain words: Input handling: hostile text, line breaks and operating-system commands. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_static_rules.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-006, US-SEC01-012, US-SEC01-013
@subtask  ST-SEC01-006-BE-05
"""

class StaticRulesGate:
    """
    @class StaticRulesGate
    @story US-SEC01-006, US-SEC01-012, US-SEC01-013
    @subtask ST-SEC01-006-BE-05
    @owasp A03 AC-SEC-PLT-18
    In plain words: Input handling: hostile text, line breaks and operating-system commands.
    @dependencies none
    Class RTM: US-SEC01-006, US-SEC01-012, US-SEC01-013 | ST-SEC01-006-BE-05 | no contract | A03 AC-SEC-PLT-18
    """

    def run(self, root):
        """
        @method StaticRulesGate.run
        @story US-SEC01-006, US-SEC01-012, US-SEC01-013
        """
        # TODO: No shell and no command from input (static rule)
        raise NotImplementedError

    def scan_file(self, path):
        """
        @method StaticRulesGate.scan_file
        @story US-SEC01-006, US-SEC01-012, US-SEC01-013
        """
        # TODO: No shell and no command from input (static rule)
        raise NotImplementedError

