"""
@file     scripts/test_gate_log_scan.py
@module   Audit and logging
@description
  Unit tests of LogScanGate, including a run over logs written through the real masking filter.
  In plain words: a log folder with a key, token, hash, image or face vector fails; a masked one passes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_log_scan.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-04
"""
import base64
import logging

import pytest

from libs.observability import LogMaskingService
from scripts.gate_log_scan import LogScanGate, main

KEY = "kid_test_001.syntheticSecretValue0123456789abc"
HEX64 = "cd34" * 16
IMAGE = base64.b64encode(bytes(range(256)) * 2).decode()
VECTOR = ", ".join(f"{i / 9:.4f}" for i in range(1, 513))
JWT = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ0ZXN0MTIzNDU2Nzg5MCJ9.c2lnbmF0dXJlc2lnbmF0dXJl"  # test-only- synthetic value


def _folder(tmp_path, text, name="run.log"):
    (tmp_path / name).write_text(text, encoding="utf-8")
    return tmp_path


class TestGateLogScan:
    """
    @class TestGateLogScan
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-04
    In plain words: the tests of this piece.
    """

    @pytest.mark.security
    def test_tc_sec01_017_s02(self, tmp_path):
        """
        @tc TC-SEC01-017-S02
        @story US-SEC01-017
        @ac AC-SEC01-017-02
        In plain words: logs of a test run pass only when the masking filter ran; raw logs with secrets fail the build.
        """
        raw_dir = tmp_path / "raw"
        raw_dir.mkdir()
        raw = _folder(raw_dir, f"INFO key {KEY} hash {HEX64} img {IMAGE} vec {VECTOR}\n")
        assert LogScanGate().run(str(raw)).passed is False
        masked_dir = tmp_path / "masked"
        masked_dir.mkdir()
        self._write_through_filter(masked_dir / "run.log", f"key {KEY} hash {HEX64} img {IMAGE} vec {VECTOR}")
        assert LogScanGate().run(str(masked_dir)).passed is True

    @staticmethod
    def _write_through_filter(path, message):
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.addFilter(LogMaskingService())
        log = logging.getLogger("gate-scan-s02")
        log.propagate = False
        log.addHandler(handler)
        log.error("%s", message)
        handler.close()
        log.removeHandler(handler)

    @pytest.mark.parametrize("line,rule", [
        (f"call {KEY}", "api-key"),
        ("Authorization: Bearer abcdefghijklmnopqrstuvwxyz012345", "bearer-token"),  # test-only- synthetic value
        (f"jwt {JWT}", "jwt"),
        (f"hash {HEX64}", "hash"),
        (f"photo data:image/png;base64,{IMAGE}", "base64-image"),
        (f"blob {IMAGE}", "base64-blob"),
        (f"embedding [{VECTOR}]", "vector"),
        ("dsn postgres://app:hunter22pw@db/prod", "url-with-password"),  # test-only- synthetic value
    ])
    def test_each_shape_fails_the_gate(self, tmp_path, line, rule):
        """
        @tc -
        @story US-SEC01-017
        In plain words: every named shape is found and the finding names the rule, not the value.
        """
        result = LogScanGate().run(str(_folder(tmp_path, f"ok line\n{line}\n")))
        assert not result.passed and result.exit_code == 1
        assert any(f.endswith(f": {rule}") and ":2:" in f for f in result.findings)
        assert not any(KEY.split(".")[1] in f or HEX64 in f for f in result.findings)

    def test_clean_logs_pass_including_masked_values(self, tmp_path):
        """
        @tc -
        @story US-SEC01-017
        In plain words: ordinary lines, uuids and `***` do not trip the gate.
        """
        text = "INFO request 1b4e28ba-2fa1-11d2-883f-0016d3cca427 key=*** done\nstatus 200 in 12 ms\n"
        assert LogScanGate().run(str(_folder(tmp_path, text))).passed

    def test_missing_folder_fails_and_nested_files_are_scanned(self, tmp_path):
        """
        @tc -
        @story US-SEC01-017
        In plain words: a folder that is not there fails; a log in a sub folder is still read.
        """
        assert not LogScanGate().run(str(tmp_path / "nope")).passed
        sub = tmp_path / "a" / "b"
        sub.mkdir(parents=True)
        (sub / "x.log").write_text(f"hash {HEX64}\n", encoding="utf-8")
        assert not LogScanGate().run(str(tmp_path)).passed

    def test_main_exit_code(self, tmp_path, capsys):
        """
        @tc -
        @story US-SEC01-017
        In plain words: the command line exits 1 on a hit and 0 on clean logs, and prints no value.
        """
        assert main(["gate", str(_folder(tmp_path, f"hash {HEX64}\n"))]) == 1
        assert HEX64 not in capsys.readouterr().out
        clean = tmp_path / "clean"
        clean.mkdir()
        assert main(["gate", str(clean)]) == 0
