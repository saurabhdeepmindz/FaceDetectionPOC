"""
@file     tests/security/log_scan_util.py
@module   Access control
@description
  LogScanner scan. Finds key; secret; image or template patterns in the logs of a run.
  In plain words: LogScanner scan. Finds key; secret; image or template patterns in the logs of a run. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/log_scan_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-010
@subtask  ST-API09-010-BE-01
"""

class LogScanner:
    """
    @class LogScanner
    @story US-API09-010
    @subtask ST-API09-010-BE-01
    @owasp A02 AC-SEC-API-09-14
    In plain words: part of LogScanner scan. Finds key; secret; image or template patterns in the logs of a run.
    @dependencies none
    Class RTM: US-API09-010 | ST-API09-010-BE-01 | no contract | A02 AC-SEC-API-09-14
    """

    def run(self):
        """
        @method LogScanner.run
        @story US-API09-010
        """
        # TODO: No key, secret, image or template in the logs of a full test run
        raise NotImplementedError

class TestLogScanUtil:
    """
    @class TestLogScanUtil
    @story US-API09-010
    @subtask ST-API09-010-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_010_s01(self):
        """
        @tc TC-API09-010-S01
        @story US-API09-010
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

