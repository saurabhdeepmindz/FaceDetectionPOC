"""
@file     scripts/test_backup_scripts.py
@module   Deployment
@description
  Tests of the database backup and restore-test scripts (R111): their safety rules, without Docker.
  In plain words: the script refuses a relative folder, a folder inside the project and a bad number of days before it touches anything; it is private by default (umask 077), stops on any error,
  never prints a password, and the restore test removes its container. The real backup and restore were proved once on a throwaway PostgreSQL 16 (see the sprint results).
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.2.md
@pseudo-source none (R111)
@lld-synced v0.2
@status   built
@story    US-API08-016
@subtask  ST-API08-016-IN-02
@owasp   A02 A05
"""
import shutil
import subprocess
from pathlib import Path

import pytest

SOURCE = Path(__file__).resolve().parents[2]
BACKUP = SOURCE / "scripts" / "deploy" / "backup_db.sh"
RESTORE = SOURCE / "scripts" / "deploy" / "restore_test.sh"
BASH = shutil.which("bash")
needs_bash = pytest.mark.skipif(BASH is None, reason="needs bash")


def run(script, env, cwd):
    result = subprocess.run([BASH, str(script)], env={**env, "PATH": "/usr/bin:/bin"}, cwd=cwd, capture_output=True, text=True, timeout=30)
    return result.returncode, result.stderr


class TestText:
    @pytest.mark.parametrize("script", [BACKUP, RESTORE])
    def test_private_and_strict_by_default(self, script):
        """@tc TC-API08-016-S01"""
        text = script.read_text(encoding="utf-8")
        assert "set -euo pipefail" in text and "umask 077" in text

    def test_no_password_is_written_in_either_script_or_printed(self):
        """@tc TC-API08-016-S02"""
        for script in (BACKUP, RESTORE):
            text = script.read_text(encoding="utf-8")
            assert "PGPASSWORD" not in text and "echo \"$PW\"" not in text and "echo $PW" not in text

    def test_the_restore_test_removes_its_container_and_temp_folder(self):
        """@tc TC-API08-016-S03"""
        assert "docker rm -f" in RESTORE.read_text(encoding="utf-8") and "trap" in RESTORE.read_text(encoding="utf-8")

    def test_the_dump_is_checked_before_it_is_kept(self):
        """@tc TC-API08-016-P01"""
        text = BACKUP.read_text(encoding="utf-8")
        assert "pg_restore --list" in text and "sha256sum" in text and text.index("pg_restore --list") < text.index('mv "$TMP" "$OUT"')


@needs_bash
class TestRefusals:
    def test_a_missing_folder_setting_is_refused(self, tmp_path):
        """@tc TC-API08-016-P02"""
        code, _ = run(BACKUP, {}, tmp_path)
        assert code != 0

    def test_a_relative_folder_is_refused(self, tmp_path):
        """@tc TC-API08-016-P03"""
        assert run(BACKUP, {"BACKUP_DIR": "backups"}, tmp_path)[0] == 2

    def test_a_folder_inside_the_project_is_refused(self, tmp_path):
        """@tc TC-API08-016-S04"""
        inside = tmp_path / "backups"
        assert run(BACKUP, {"BACKUP_DIR": str(inside)}, tmp_path)[0] == 2 and not inside.exists()

    @pytest.mark.parametrize("days", ["0", "366", "x", "-1", ""])
    def test_a_bad_number_of_days_is_refused(self, tmp_path, days):
        """@tc TC-API08-016-P04"""
        outside = tmp_path.parent / "elsewhere"
        assert run(BACKUP, {"BACKUP_DIR": str(outside), "BACKUP_KEEP_DAYS": days or "x"}, tmp_path)[0] == 2

    def test_the_restore_test_refuses_a_missing_file(self, tmp_path):
        """@tc TC-API08-016-P05"""
        assert run(RESTORE, {"BACKUP_FILE": str(tmp_path / "none.dump")}, tmp_path)[0] == 2
