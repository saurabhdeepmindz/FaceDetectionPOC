"""
@file     tests/api/fakes/fake_quality_gate.py
@module   Platform security
@description
  FakeQualityGate assess (good, no face, two faces, too small, spoof by file name).
  In plain words: FakeQualityGate assess (good, no face, two faces, too small, spoof by file name). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/tests/api/fakes/fake_quality_gate.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-009
@subtask  ST-TEN03-009-IN-02
@contract C-TEN03-01
"""

class FakeQualityGate:
    """
    @class FakeQualityGate
    @story US-TEN03-009
    @subtask ST-TEN03-009-IN-02
    @contract C-TEN03-01
    In plain words: part of FakeQualityGate assess (good, no face, two faces, too small, spoof by file name).
    @dependencies none
    Class RTM: US-TEN03-009 | ST-TEN03-009-IN-02 | C-TEN03-01
    """

    def run(self):
        """
        @method FakeQualityGate.run
        @story US-TEN03-009
        """
        # TODO: steps of FakeQualityGate.run as the LLD slice describes them
        raise NotImplementedError

class TestFakeQualityGate:
    """
    @class TestFakeQualityGate
    @story US-TEN03-009
    @subtask ST-TEN03-009-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_placeholder(self):
        """
        @tc -
        @story US-TEN03-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

