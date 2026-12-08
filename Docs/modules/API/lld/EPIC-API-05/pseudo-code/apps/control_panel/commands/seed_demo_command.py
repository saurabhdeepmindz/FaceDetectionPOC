"""
@file     apps/control_panel/commands/seed_demo_command.py
@module   Front-end shared pieces
@description
  Test keys: sample data only, not counted, marked as test.
  In plain words: Test keys: sample data only, not counted, marked as test. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/control_panel/commands/seed_demo_command.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-008
@subtask  ST-API05-008-BE-03
@contract C-API05-08, C-TEN-07, C-TEN07-04
"""

class SeedDemoCommand:
    """
    @class SeedDemoCommand
    @story US-API05-008
    @subtask ST-API05-008-BE-03
    @contract C-API05-08, C-TEN-07, C-TEN07-04
    In plain words: Test keys: sample data only, not counted, marked as test.
    @dependencies none
    Class RTM: US-API05-008 | ST-API05-008-BE-03 | C-API05-08, C-TEN-07, C-TEN07-04
    """

    def seed_sandbox(self):
        """
        @method SeedDemoCommand.seed_sandbox
        @story US-API05-008
        """
        # TODO: step 1: Create the sandbox tenant (if absent), synthetic employees and one `sk_test_` key; print the secret once. Idempotent; refuses to run with the production profile.
        raise NotImplementedError

