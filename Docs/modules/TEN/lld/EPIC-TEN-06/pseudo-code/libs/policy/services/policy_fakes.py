"""
@file     libs/policy/services/policy_fakes.py
@module   Session and credentials
@description
  Checks read the saved values (recognition, presence gate, live-person).
  In plain words: Checks read the saved values (recognition, presence gate, live-person). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/libs/policy/services/policy_fakes.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-013
@subtask  ST-TEN06-013-IN-04
@contract C-TEN06-05
"""

class FakePolicyReadPort:
    """
    @class FakePolicyReadPort
    @story US-TEN06-013
    @subtask ST-TEN06-013-IN-04
    @contract C-TEN06-05
    In plain words: Checks read the saved values (recognition, presence gate, live-person).
    @dependencies none
    Class RTM: US-TEN06-013 | ST-TEN06-013-IN-04 | C-TEN06-05
    """

    def read(self):
        """
        @method FakePolicyReadPort.read
        @story US-TEN06-013
        """
        # TODO: steps of FakePolicyReadPort.read as the LLD slice describes them
        raise NotImplementedError

    def set(self):
        """
        @method FakePolicyReadPort.set
        @story US-TEN06-013
        """
        # TODO: steps of FakePolicyReadPort.set as the LLD slice describes them
        raise NotImplementedError

