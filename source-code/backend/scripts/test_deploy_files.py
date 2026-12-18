"""
@file     scripts/test_deploy_files.py
@module   Configuration and delivery
@description
  Tests of the deployment files of the admin application.
  In plain words: the deployment compose file keeps every secret as a name read from the environment, publishes only on the local address, has a health check for each long-running service, runs the migrations before the admin API, and the example file lists every name the compose file reads.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API08-001
@subtask  ST-API08-001-BE-10
@contract none
@owasp    A02 A05
"""
import re
from pathlib import Path

import yaml

SOURCE = Path(__file__).resolve().parents[2]
COMPOSE = SOURCE / "docker-compose.deploy.yml"
EXAMPLE = SOURCE / ".env.deploy.example"
PRODUCTION = SOURCE / "docker-compose.production.yml"


def _compose() -> dict:
    return yaml.safe_load(COMPOSE.read_text(encoding="utf8"))


class TestDeployCompose:
    def test_has_the_six_services(self) -> None:
        assert set(_compose()["services"]) == {"postgres", "redis", "migrate", "admin-api", "recognition-api", "console"}

    def test_every_secret_is_a_name_not_a_value(self) -> None:
        text = COMPOSE.read_text(encoding="utf8")
        for name in ("POSTGRES_PASSWORD", "FDAPI_APP_PASSWORD", "FDAPI_PLATFORM_PASSWORD", "AUDIT_HMAC_KEY", "SECRET_CIPHER_KEY"):
            assert re.search(rf"{name}: \$\{{{name}:\?", text) or f"${{{name}}}" in text

    def test_only_local_ports_are_published(self) -> None:
        for service in _compose()["services"].values():
            for port in service.get("ports", []):
                assert str(port).startswith("127.0.0.1:")

    def test_documentation_pages_are_closed(self) -> None:
        assert _compose()["services"]["admin-api"]["environment"]["DOCS_ENABLED"] == "false"

    def test_the_admin_api_waits_for_the_migrations(self) -> None:
        depends = _compose()["services"]["admin-api"]["depends_on"]
        assert depends["migrate"]["condition"] == "service_completed_successfully"
        assert depends["redis"]["condition"] == "service_healthy"

    def test_the_console_waits_for_a_healthy_api(self) -> None:
        assert _compose()["services"]["console"]["depends_on"]["admin-api"]["condition"] == "service_healthy"

    def test_the_admin_api_runs_the_admin_entry(self) -> None:
        assert "apps.admin_api.asgi:app" in _compose()["services"]["admin-api"]["command"]

    def test_data_lives_in_named_volumes(self) -> None:
        assert set(_compose()["volumes"]) == {"pgdata", "redisdata"}


class TestDeployExample:
    def test_lists_every_name_the_compose_file_reads(self) -> None:
        wanted = set(re.findall(r"\$\{([A-Z_]+)", COMPOSE.read_text(encoding="utf8")))
        listed = {line.split("=", 1)[0] for line in EXAMPLE.read_text(encoding="utf8").splitlines() if "=" in line and not line.startswith("#")}
        assert wanted <= listed, sorted(wanted - listed)

    def test_holds_no_value(self) -> None:
        for line in EXAMPLE.read_text(encoding="utf8").splitlines():
            if "=" in line and not line.startswith("#"):
                assert line.split("=", 1)[1] == "", line


class TestImages:
    def test_both_images_run_without_administrator_rights(self) -> None:
        for path in (SOURCE / "backend" / "Dockerfile", SOURCE / "frontend" / "Dockerfile"):
            text = path.read_text(encoding="utf8")
            assert re.search(r"^USER fdapi$", text, re.M), path.name
            assert "HEALTHCHECK" in text, path.name

    def test_the_console_build_is_standalone(self) -> None:
        assert "output: 'standalone'" in (SOURCE / "frontend" / "next.config.ts").read_text(encoding="utf8")


class TestProductionOverlay:
    def _overlay(self) -> dict:
        return yaml.safe_load(PRODUCTION.read_text(encoding="utf8"))["services"]

    def test_the_admin_api_runs_the_production_profile_with_full_checks(self) -> None:
        env = self._overlay()["admin-api"]["environment"]
        assert env["ENVIRONMENT"] == "production"
        assert env["DATABASE_SSL_MODE"] == "verify-full"
        assert env["REDIS_TLS"] == "true" and env["REDIS_URL"].startswith("rediss://")
        assert env["TLS_CA_FILE"] == "/certs/ca.pem"

    def test_redis_takes_only_tls_connections(self) -> None:
        command = self._overlay()["redis"]["command"]
        assert command[command.index("--port") + 1] == "0"
        assert "--tls-port" in command

    def test_postgres_turns_tls_on(self) -> None:
        assert "ssl=on" in self._overlay()["postgres"]["command"]

    def test_the_migrations_check_the_server_certificate(self) -> None:
        assert "sslmode=verify-full" in " ".join(self._overlay()["migrate"]["command"])

    def test_the_certificates_are_mounted_read_only_and_ignored(self) -> None:
        for service in self._overlay().values():
            assert any(str(v).endswith("/certs:ro") for v in service["volumes"])
        assert "certs/" in (SOURCE / ".gitignore").read_text(encoding="utf8").splitlines()
        assert "certs/" in (SOURCE / ".dockerignore").read_text(encoding="utf8").splitlines()

    def test_the_console_has_the_trusted_address(self) -> None:
        base = _compose()["services"]
        assert base["console"]["networks"]["default"]["ipv4_address"] in base["admin-api"]["environment"]["TRUSTED_PROXIES"]

    def test_the_recognition_api_runs_the_production_profile_with_full_checks(self) -> None:
        env = self._overlay()["recognition-api"]["environment"]
        assert env["ENVIRONMENT"] == "production"
        assert env["DOCS_ENABLED"] == "${RECOGNITION_DOCS_ENABLED:-true}"
        assert env["HSTS_ENABLED"] == "true"
        assert env["DATABASE_SSL_MODE"] == "verify-full"
        assert env["REDIS_TLS"] == "true" and env["REDIS_URL"].startswith("rediss://")
        assert env["TLS_CA_FILE"] == "/certs/ca.pem"

    def test_both_apis_mount_models_read_only_for_enrolment(self) -> None:
        base = _compose()["services"]
        for name in ("admin-api", "recognition-api"):
            assert any(str(v).endswith("/app/models:ro") for v in base[name]["volumes"])
        assert "127.0.0.1" in base["recognition-api"]["environment"]["TRUSTED_PROXIES"]

    def test_nginx_reverse_proxy_config_exists_with_https_and_body_cap(self) -> None:
        conf = (SOURCE / "deploy" / "nginx" / "fdapi.conf").read_text(encoding="utf8")
        assert "X-Forwarded-Proto https;" in conf
        assert "client_max_body_size 50m;" in conf
        assert "127.0.0.1:3000" in conf and "127.0.0.1:8020" in conf
