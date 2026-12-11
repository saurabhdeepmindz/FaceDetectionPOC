"""
@file     scripts/test_server_setup_script.py
@module   Deployment
@description
  Tests of the one-server setup script (R113): its refusals, its dry run and its safety rules, without Docker or root.
  In plain words: it needs the console address, refuses a plain http address, changes nothing in a dry run, never overwrites a settings file, and makes the secrets file private.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.2.md
@pseudo-source none (R113)
@lld-synced v0.2
@status   built
@story    US-API08-017
@subtask  ST-API08-017-IN-02
@owasp   A02 A05
"""
import shutil
import subprocess
from pathlib import Path

import pytest

SOURCE = Path(__file__).resolve().parents[2]
SCRIPT = SOURCE / "scripts" / "deploy" / "server_setup.sh"
BASH = shutil.which("bash")
needs_bash = pytest.mark.skipif(BASH is None or shutil.which("openssl") is None, reason="needs bash and openssl")


def run(args, env, cwd):
    result = subprocess.run([BASH, str(SCRIPT), *args], env=env, cwd=cwd, capture_output=True, text=True, timeout=60)
    return result.returncode, result.stdout, result.stderr


def folder(tmp_path):
    (tmp_path / "docker-compose.deploy.yml").write_text("services: {}\n", encoding="utf-8")
    shutil.copy(SOURCE / ".env.deploy.example", tmp_path / ".env.deploy.example")
    return tmp_path


def environment(**extra):
    import os

    return {**os.environ, **extra}


class TestText:
    def test_strict_private_and_every_install_or_tunnel_step_sits_behind_a_flag(self):
        """@tc TC-API08-017-S01"""
        text = SCRIPT.read_text(encoding="utf-8")
        assert "set -euo pipefail" in text and "umask 077" in text and "chmod 600 .env.deploy" in text
        for forbidden in ("yum install", "curl ", "wget ", "ufw ", "iptables", "docker compose up", "cloudflared tunnel run"):
            assert forbidden not in text.replace("docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up", "")
        assert 'if [ "$TUNNEL" = 1 ]' in text and "elif [ \"$INSTALL_DOCKER\" = 1 ]" in text  # R116: the two optional steps are guarded by their flags

    def test_no_secret_is_printed(self):
        """@tc TC-API08-017-S02"""
        text = SCRIPT.read_text(encoding="utf-8")
        assert "echo \"$(openssl" not in text and "cat .env.deploy" not in text


@needs_bash
class TestRun:
    def test_it_must_run_from_the_source_folder(self, tmp_path):
        """@tc TC-API08-017-P01"""
        assert run([], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)[0] == 2

    def test_the_console_address_is_required_and_must_be_https_without_a_slash(self, tmp_path):
        """@tc TC-API08-017-P02"""
        folder(tmp_path)
        env = {k: v for k, v in environment().items() if k != "CONSOLE_BASE_URL"}
        assert run([], env, tmp_path)[0] != 0
        assert run([], environment(CONSOLE_BASE_URL="http://c.example.org"), tmp_path)[0] == 2
        assert run([], environment(CONSOLE_BASE_URL="https://c.example.org/"), tmp_path)[0] == 2

    def test_a_dry_run_changes_nothing(self, tmp_path):
        """@tc TC-API08-017-P03"""
        folder(tmp_path)
        before = sorted(p.name for p in tmp_path.iterdir())
        code, out, _ = run(["--dry-run"], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)
        assert code == 0 and "would write .env.deploy" in out and sorted(p.name for p in tmp_path.iterdir()) == before

    def test_an_existing_settings_file_is_never_replaced(self, tmp_path):
        """@tc TC-API08-017-P04"""
        folder(tmp_path)
        (tmp_path / ".env.deploy").write_text("KEEP=me\n", encoding="utf-8")
        code, out, _ = run(["--dry-run"], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)
        assert code == 0 and "left as it is" in out and (tmp_path / ".env.deploy").read_text(encoding="utf-8") == "KEEP=me\n"


@needs_bash
class TestOptionalSteps:
    """R116: the Docker install, the swap size and the tunnel exist only when asked for."""

    def test_without_a_flag_none_of_the_three_steps_appears(self, tmp_path):
        """@tc TC-API08-017-P05"""
        folder(tmp_path)
        code, out, _ = run(["--dry-run"], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)
        assert code == 0 and "apt-get" not in out and "tunnel" not in out.lower().replace("no tunnel", "")

    def test_the_flags_show_their_steps_in_a_dry_run_and_change_nothing(self, tmp_path):
        """@tc TC-API08-017-P06"""
        folder(tmp_path)
        before = sorted(p.name for p in tmp_path.iterdir())
        code, out, _ = run(["--dry-run", "--install-docker", "--tunnel", "--swap-gb", "4"], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)
        assert code == 0 and "would register the tunnel" in out and sorted(p.name for p in tmp_path.iterdir()) == before
        if "found:" not in out:
            assert "apt-get install" in out

    @pytest.mark.parametrize("args", [["--swap-gb", "0"], ["--swap-gb", "65"], ["--swap-gb", "x"], ["--swap-gb"], ["--nonsense"]])
    def test_bad_options_are_refused(self, tmp_path, args):
        """@tc TC-API08-017-P07"""
        folder(tmp_path)
        assert run(["--dry-run", *args], environment(CONSOLE_BASE_URL="https://c.example.org"), tmp_path)[0] == 2

    def test_a_real_tunnel_run_needs_the_program_and_a_token_file(self, tmp_path):
        """@tc TC-API08-017-S03"""
        folder(tmp_path)
        env = environment(CONSOLE_BASE_URL="https://c.example.org", PATH="/nonexistent-" + str(tmp_path))
        # no cloudflared on this path, so a real run is refused before anything is changed (docker check comes first, so it is skipped by pre-made certs and .env.deploy)
        (tmp_path / ".env.deploy").write_text("KEEP=me\n", encoding="utf-8")
        (tmp_path / "certs").mkdir()
        (tmp_path / "certs" / "ca.pem").write_text("x", encoding="utf-8")
        code, _, _ = run(["--tunnel"], env, tmp_path)
        assert code != 0 and (tmp_path / ".env.deploy").read_text(encoding="utf-8") == "KEEP=me\n"
