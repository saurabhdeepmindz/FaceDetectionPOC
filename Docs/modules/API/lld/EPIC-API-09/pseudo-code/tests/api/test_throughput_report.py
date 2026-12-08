"""
@file     tests/api/test_throughput_report.py
@module   Access control
@description
  Throughput on one 8-core server and one T4 GPU server.
  In plain words: Throughput on one 8-core server and one T4 GPU server. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/api/test_throughput_report.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-017
@subtask  ST-API09-017-IN-02
"""

class TestThroughputReport:
    """
    @class TestThroughputReport
    @story US-API09-017
    @subtask ST-API09-017-IN-02
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_not_measured_when_no_gpu_claim(self):
        """
        @tc TC-API09-017-P01
        @story US-API09-017
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

