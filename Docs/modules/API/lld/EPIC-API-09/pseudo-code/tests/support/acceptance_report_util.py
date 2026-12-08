"""
@file     tests/support/acceptance_report_util.py
@module   Access control
@description
  AcceptanceReportWriter write; _validate_fields. Writes docs/releases/R<n>/acceptance/<date>-<kind>/index.json plus the attached files.
  In plain words: AcceptanceReportWriter write; _validate_fields. Writes docs/releases/R<n>/acceptance/<date>-<kind>/index.json plus the attached files. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/support/acceptance_report_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-019
@subtask  ST-API09-019-IN-01
"""

class AcceptanceReportWriter:
    """
    @class AcceptanceReportWriter
    @story US-API09-019
    @subtask ST-API09-019-IN-01
    @owasp A09 AC-SEC-API-09-17
    In plain words: part of AcceptanceReportWriter write; _validate_fields. Writes docs/releases/R<n>/acceptance/<date>-<kind>/index.json plus the attached files.
    @dependencies none
    Class RTM: US-API09-019 | ST-API09-019-IN-01 | no contract | A09 AC-SEC-API-09-17
    """

    def run(self):
        """
        @method AcceptanceReportWriter.run
        @story US-API09-019
        """
        # TODO: Each acceptance run stores a report with date, release, environment and who ran it
        raise NotImplementedError

class TestAcceptanceReportUtil:
    """
    @class TestAcceptanceReportUtil
    @story US-API09-019
    @subtask ST-API09-019-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_019_p02(self):
        """
        @tc TC-API09-019-P02
        @story US-API09-019
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_019_e02(self):
        """
        @tc TC-API09-019-E02
        @story US-API09-019
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_019_s01(self):
        """
        @tc TC-API09-019-S01
        @story US-API09-019
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

