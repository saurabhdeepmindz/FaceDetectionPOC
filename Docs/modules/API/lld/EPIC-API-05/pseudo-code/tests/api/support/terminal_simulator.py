"""
@file     tests/api/support/terminal_simulator.py
@module   Access control
@description
  TerminalSimulator send_burst; send_single; receive_webhook.
  In plain words: TerminalSimulator send_burst; send_single; receive_webhook. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/tests/api/support/terminal_simulator.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-014
@subtask  ST-API05-014-IN-01
@contract C-API05-11, C-API05-12
"""

class TerminalSimulator:
    """
    @class TerminalSimulator
    @story US-API05-014
    @subtask ST-API05-014-IN-01
    @contract C-API05-11, C-API05-12
    In plain words: part of TerminalSimulator send_burst; send_single; receive_webhook.
    @dependencies none
    Class RTM: US-API05-014 | ST-API05-014-IN-01 | C-API05-11, C-API05-12
    """

    def run(self):
        """
        @method TerminalSimulator.run
        @story US-API05-014
        """
        # TODO: steps of TerminalSimulator.run as the LLD slice describes them
        raise NotImplementedError

class TestTerminalSimulator:
    """
    @class TestTerminalSimulator
    @story US-API05-014
    @subtask ST-API05-014-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api05_014_p01(self):
        """
        @tc TC-API05-014-P01
        @story US-API05-014
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

