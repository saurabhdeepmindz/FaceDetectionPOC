"""
@file     tests/accuracy/run_evaluation.py
@module   Access control
@description
  EvaluationRunner run; purge_pictures; _write_report. Report holds data set; picture counts; model versions; threshold; the four figures; curves; misses; against the FR-043 targets; pictures appear in no log or report.
  In plain words: EvaluationRunner run; purge_pictures; _write_report. Report holds data set; picture counts; model versions; threshold; the four figures; curves; misses; against the FR-043 targets; pictures appear in no log or report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/accuracy/run_evaluation.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-015
@subtask  ST-API09-015-IN-01
"""

class EvaluationRunner:
    """
    @class EvaluationRunner
    @story US-API09-015
    @subtask ST-API09-015-IN-01
    @owasp A02 AC-SEC-API-09-15
    In plain words: part of EvaluationRunner run; purge_pictures; _write_report. Report holds data set; picture counts; model versions; threshold; the four figures; curves; misses; against the FR-043 targets; pictures appear in no log or report.
    @dependencies none
    Class RTM: US-API09-015 | ST-API09-015-IN-01 | no contract | A02 AC-SEC-API-09-15
    """

    def run(self):
        """
        @method EvaluationRunner.run
        @story US-API09-015
        """
        # TODO: step 1: Check the minimum counts: 200 people with 5 or more photos, 300 or more attacks per type, 500 or more live trials (HLD 15.3). (uses dataset manifest)
        # TODO: step 2: Run genuine and impostor trials and attack trials through the public calls. (uses EPIC-API-02, EPIC-API-03)
        # TODO: step 3: Compute FAR, FRR, APCER, BPCER, curves and the list of misses; compare with the FR-043 targets. (uses EPIC-TEN-10 target list)
        # TODO: step 4: `_write_report`, then `purge_pictures` (control A02); the pictures never reach a log. (uses AcceptanceReportWriter.write)
        raise NotImplementedError

class TestRunEvaluation:
    """
    @class TestRunEvaluation
    @story US-API09-015
    @subtask ST-API09-015-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_015_p01(self):
        """
        @tc TC-API09-015-P01
        @story US-API09-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_015_e01(self):
        """
        @tc TC-API09-015-E01
        @story US-API09-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_tc_api09_015_s01(self):
        """
        @tc TC-API09-015-S01
        @story US-API09-015
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

