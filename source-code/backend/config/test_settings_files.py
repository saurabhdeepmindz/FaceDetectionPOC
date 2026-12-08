"""
@file     config/test_settings_files.py
@module   Configuration and delivery
@description
  Supporting test of the settings files: Dockerfile, ignore file, example environment file, compose file, roles script.
  In plain words: the container does not run as the administrator, secrets are not copied or stored, and the
  database roles are set up so the app role cannot skip row level security.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (settings files card)
@lld-synced v0.1
@status   built
@story    US-SEC01-022
@subtask  ST-SEC01-022-BE-02
"""
import re
from pathlib import Path

import pytest

from config.security_settings import SecuritySettings

ROOT = Path(__file__).resolve().parents[2]


def _text(*parts: str) -> str:
    return ROOT.joinpath(*parts).read_text(encoding="utf-8")


class TestSettingsFiles:
    """
    @class TestSettingsFiles
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-02
    In plain words: reads the delivery files the way a reviewer does.
    """

    @pytest.mark.security
    def test_dockerfile_ends_as_non_root_user(self):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-02
        In plain words: the last USER line of the Dockerfile is not root.
        """
        users = re.findall(r"^USER\s+(\S+)", _text("backend", "Dockerfile"), re.MULTILINE)
        assert users and users[-1].split(":")[0] not in ("root", "0")

    def test_dockerfile_never_copies_the_env_file(self):
        """
        @story US-SEC01-022
        In plain words: no COPY or ADD line takes a .env file or a whole folder tree from the context root.
        """
        for line in _text("backend", "Dockerfile").splitlines():
            if line.split(" ")[0] in ("COPY", "ADD"):
                assert ".env" not in line and not re.search(r"\s\.\s", line + " ")

    def test_dockerignore_keeps_env_and_keys_out(self):
        """
        @story US-SEC01-022
        In plain words: the ignore file lists .env files, keys and certificates.
        """
        lines = _text(".dockerignore").splitlines()
        for needed in (".env", ".env.*", "*.pem", "*.key"):
            assert needed in lines

    def test_env_example_lists_names_only_and_every_setting(self):
        """
        @story US-SEC01-022
        @ac AC-SEC01-022-02
        In plain words: every setting name is in the example file with no value, and JWT_SECRET is gone.
        """
        text = _text(".env.example")
        names = {line.rstrip("=") for line in text.splitlines() if line and not line.startswith("#")}
        for line in text.splitlines():
            if line and not line.startswith("#"):
                assert re.fullmatch(r"[A-Z][A-Z0-9_]*=", line)
        assert "JWT_SECRET" not in names
        for field in SecuritySettings.model_fields:
            assert field.upper() in names, field

    def test_compose_has_no_literal_password_and_loads_roles_script(self):
        """
        @story US-SEC01-022
        In plain words: compose passwords come from the shell, the database port is local only, roles script is mounted.
        """
        text = _text("docker-compose.yml")
        assert not re.search(r"^\s+\w*PASSWORD:\s*(?!\$\{)\S", text, re.MULTILINE)
        assert "init_roles.sql" in text
        assert "127.0.0.1:${FDAPI_PG_PORT:-5432}:5432" in text  # local only; the host port can be changed
        assert not re.search(r'"(?!127\.0\.0\.1)[^"]*:\d+:\d+"', text)  # no port is opened to the network

    def test_roles_script_creates_app_role_without_bypass_and_no_password_literal(self):
        """
        @story US-SEC01-022
        In plain words: fdapi_app cannot bypass row level security; role passwords are read from the environment.
        """
        sql = _text("scripts", "db", "init_roles.sql")
        app_role = re.search(r"CREATE ROLE fdapi_app[^;]*;", sql, re.DOTALL)
        assert app_role and "NOBYPASSRLS" in app_role.group(0) and "NOSUPERUSER" in app_role.group(0)
        assert "fdapi_platform" in sql and r"\getenv" in sql
        assert not re.search(r"PASSWORD\s+'", sql)
