"""
@file     scripts/test_gate_common.py
@module   Configuration and delivery
@description
  Tests of GateResult and the secrets scan gate.
  In plain words: plants fake secrets in a repository, a fixture folder, a log folder and an image folder and checks
  the gate names them (without printing the value), and passes clean files and the real repository.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_common.py
@lld-synced v0.1
@status   built
@story    US-SEC01-023
@subtask  ST-SEC01-023-BE-01
"""
from pathlib import Path

import pytest

from scripts.gate_common import GateResult
from scripts.gate_secrets_scan import SecretsScanGate, main

SOURCE_ROOT = Path(__file__).resolve().parents[2]
# Secret shapes are built at run time so that this file holds none (the gate scans its own repository).
FAKE_VALUES = {
    "private_key": "-----BEGIN " + "RSA PRIVATE KEY-----\nMIIsynthetic\n-----END " + "RSA PRIVATE KEY-----\n",
    "aws_key_id": "key_id = " + "AKIA" + "ABCDEFGHIJKLMNOP\n",
    "assigned_secret": "client_secret = '" + "synthetic0123456789abcdef" + "'\n",
    "bearer_token": "Authorization: Bearer " + "abcdefghijklmnopqrstuvwxyz0123" + "\n",
    "jwt": "t = " + "eyJhbGciOiJIUzI1NiJ9" + "." + "eyJzdWIiOiJzeW50aGV0aWMifQ" + "." + "c3ludGhldGljc2ln" + "\n",
    "url_password": "DB = postgresql://app:" + "synthpass123" + "@db.internal:5432/x\n",
    "base64_image": "img = data:image/png;base64," + "A" * 150 + "\n",
}


def _plant(folder: Path, name: str, text: str) -> Path:
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class TestGateCommon:
    """
    @class TestGateCommon
    @story US-SEC01-023
    @subtask ST-SEC01-023-BE-01
    In plain words: the tests of GateResult and the secrets scan gate.
    """

    def test_gate_result_ok_and_fail(self):
        """
        @story US-SEC01-023
        In plain words: ok has no findings and exit code 0; fail keeps its findings and exit code 1.
        """
        good, bad = GateResult.ok("fine"), GateResult.fail(["a.py:1: rule"])
        assert good.passed and good.exit_code == 0 and good.findings == []
        assert not bad.passed and bad.exit_code == 1 and bad.findings == ["a.py:1: rule"]

    def test_gate_result_fail_needs_a_finding(self):
        """
        @story US-SEC01-023
        In plain words: a failure with no reason is refused, so a gate cannot fail silently.
        """
        with pytest.raises(ValueError):
            GateResult.fail([])

    @pytest.mark.security
    @pytest.mark.parametrize("kind", sorted(FAKE_VALUES))
    @pytest.mark.parametrize("place", ["repo/src/app.py", "fixtures/data.json", "logs/run.log", "image/etc/app.conf"])
    def test_tc_sec01_023_s01_planted_secret_stops_the_build(self, tmp_path, kind, place):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: a secret planted in the repository, fixtures, logs or an image folder fails the scan; the
        report names the file, line and rule but never the secret itself.
        """
        planted = _plant(tmp_path, place, "x = 1\n" + FAKE_VALUES[kind])
        result = SecretsScanGate().run([tmp_path])
        assert not result.passed and result.exit_code == 1
        assert any(planted.name in finding and ":2:" in finding for finding in result.findings), result.findings
        report = "\n".join(result.findings)
        for secret_part in ("MIIsynthetic", "ABCDEFGHIJKLMNOP", "synthetic0123456789abcdef", "abcdefghijklmnopqrstuvwxyz0123",
                            "c3ludGhldGljc2ln", "synthpass123", "A" * 40):
            assert secret_part not in report

    @pytest.mark.security
    def test_tc_sec01_023_s01_clean_files_pass_and_marker_skips_a_line(self, tmp_path):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: names without values and placeholders pass; a line marked gitleaks:allow is skipped.
        """
        _plant(tmp_path, "ok.env", "POSTGRES_PASSWORD=\nTOKEN=${TOKEN}\nsecret_key: SecretStr | None = None\n")
        _plant(tmp_path, "marked.py", FAKE_VALUES["assigned_secret"].rstrip("\n") + "  # gitleaks:allow\n")
        _plant(tmp_path, "blob.bin", "\x00" + FAKE_VALUES["aws_key_id"])
        _plant(tmp_path, ".venv/lib/x.py", FAKE_VALUES["aws_key_id"])
        assert SecretsScanGate().run([tmp_path]).passed

    @pytest.mark.security
    def test_the_developers_own_env_file_is_skipped_only_because_it_is_git_ignored(self, tmp_path):
        """@tc TC-SEC01-023-S03"""
        _plant(tmp_path, ".env", FAKE_VALUES["assigned_secret"])
        assert SecretsScanGate().run([tmp_path]).passed
        _plant(tmp_path, ".env.example", FAKE_VALUES["assigned_secret"])
        assert not SecretsScanGate().run([tmp_path]).passed
        ignored = (Path(__file__).resolve().parents[2] / ".gitignore").read_text(encoding="utf-8").splitlines()
        assert ".env" in ignored and ".env.deploy" in ignored

    def test_vendored_swagger_files_are_skipped_but_other_vendor_folders_are_not(self, tmp_path):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: the unchanged third-party files in docs/openapi/vendor are not scanned; a folder called vendor anywhere else is.
        """
        _plant(tmp_path, "docs/openapi/vendor/x.css", FAKE_VALUES["aws_key_id"])
        assert SecretsScanGate().run([tmp_path]).passed
        _plant(tmp_path, "src/vendor/x.py", FAKE_VALUES["aws_key_id"])
        assert not SecretsScanGate().run([tmp_path]).passed

    @pytest.mark.security
    def test_tc_sec01_023_s01_missing_path_fails_closed(self, tmp_path):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: a path that does not exist is a failure, not a silent pass.
        """
        assert not SecretsScanGate().run([tmp_path / "nope"]).passed

    @pytest.mark.security
    def test_tc_sec01_023_s01_repository_holds_no_secret(self):
        """
        @tc TC-SEC01-023-S01
        @story US-SEC01-023
        @ac AC-SEC01-023-01
        In plain words: the real repository (code, docs, deploy files, example env file) holds no secret.
        """
        result = SecretsScanGate().run([SOURCE_ROOT])
        assert result.passed, result.findings

    def test_main_sets_exit_code(self, tmp_path, capsys):
        """
        @story US-SEC01-023
        In plain words: the command line entry returns 1 on a finding, 0 on a clean folder, and prints no secret.
        """
        _plant(tmp_path / "bad", "a.txt", FAKE_VALUES["aws_key_id"])
        _plant(tmp_path / "good", "a.txt", "nothing here\n")
        assert main(["gate_secrets_scan", str(tmp_path / "bad")]) == 1
        assert "ABCDEFGHIJKLMNOP" not in capsys.readouterr().out
        assert main(["gate_secrets_scan", str(tmp_path / "good")]) == 0
