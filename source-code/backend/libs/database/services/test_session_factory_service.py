"""
@file     libs/database/services/test_session_factory_service.py
@module   Platform database
@description
  Tests of the TLS mode of the database link.
  In plain words: prefer leaves the driver default; require encrypts without checking; verify-ca checks the chain; verify-full checks the chain and the host name; the factory passes the context to every connection.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-07
@contract none
@owasp    A02 A05
"""
import ssl

from libs.database import create_session_factory, tls_context_of


class TestTlsContext:
    def test_prefer_and_none_leave_the_driver_default(self) -> None:
        assert tls_context_of(None) is None
        assert tls_context_of("prefer") is None

    def test_require_encrypts_without_checking_the_server(self) -> None:
        context = tls_context_of("require")
        assert context.verify_mode == ssl.CERT_NONE and context.check_hostname is False

    def test_verify_ca_checks_the_chain_only(self) -> None:
        context = tls_context_of("verify-ca")
        assert context.verify_mode == ssl.CERT_REQUIRED and context.check_hostname is False

    def test_verify_full_checks_chain_and_host_name(self) -> None:
        context = tls_context_of("verify-full")
        assert context.verify_mode == ssl.CERT_REQUIRED and context.check_hostname is True
        assert context.minimum_version >= ssl.TLSVersion.TLSv1_2


class TestFactory:
    def _captured(self, monkeypatch, *args) -> dict:
        seen: dict = {}
        from libs.database.services import session_factory_service as module

        monkeypatch.setattr(module, "create_async_engine", lambda url, **kw: seen.update(kw) or object())
        create_session_factory("postgresql+asyncpg://u:p@h/db", *args)
        return seen

    def test_the_context_goes_to_every_connection(self, monkeypatch) -> None:
        seen = self._captured(monkeypatch, "verify-full")
        assert isinstance(seen["connect_args"]["ssl"], ssl.SSLContext)

    def test_no_mode_builds_as_before(self, monkeypatch) -> None:
        assert "connect_args" not in self._captured(monkeypatch)
