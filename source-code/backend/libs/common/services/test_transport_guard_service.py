"""
@file     libs/common/services/test_transport_guard_service.py
@module   Configuration and delivery
@description
  tests of the transport guard service: secure or plain, the HTTPS address, the link settings.
  In plain words: tests of the transport guard service: secure or plain, the HTTPS address, the link settings.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_transport_guard_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-02
"""
import pytest

from config.security_settings import SecuritySettings
from libs.common.services.transport_guard_service import TransportGuardService

PROXIES = ["10.0.0.5"]


def _scope(scheme="http", client="203.0.113.9", headers=None):
    raw = [(k.lower().encode(), v.encode()) for k, v in (headers or {}).items()]
    return {"type": "http", "scheme": scheme, "client": (client, 5000), "headers": raw}


class TestTransportGuardService:
    """
    @class TestTransportGuardService
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-02
    In plain words: the tests of the transport guard service; one case per branch.
    """

    def test_tls_request_is_secure(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a request that came over TLS is secure.
        """
        assert TransportGuardService().is_secure(_scope("https"), PROXIES) is True

    def test_plain_request_is_not_secure(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a plain request is not secure.
        """
        assert TransportGuardService().is_secure(_scope(), PROXIES) is False

    def test_forwarded_header_from_listed_proxy_is_believed(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a proxy on the list may say the user came over HTTPS.
        """
        scope = _scope(client="10.0.0.5", headers={"X-Forwarded-Proto": "https"})
        assert TransportGuardService().is_secure(scope, PROXIES) is True

    def test_forwarded_header_from_stranger_is_ignored(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a sender not on the list cannot claim HTTPS with a header.
        """
        scope = _scope(headers={"X-Forwarded-Proto": "https"})
        assert TransportGuardService().is_secure(scope, PROXIES) is False

    def test_forwarded_plain_from_listed_proxy_is_not_secure(self):
        """
        @story US-SEC01-020
        In plain words: a listed proxy that says "http" does not make the request secure.
        """
        scope = _scope(client="10.0.0.5", headers={"X-Forwarded-Proto": "http"})
        assert TransportGuardService().is_secure(scope, PROXIES) is False

    def test_missing_client_is_not_trusted(self):
        """
        @story US-SEC01-020
        In plain words: a request with no client address is treated as plain.
        """
        scope = _scope(headers={"X-Forwarded-Proto": "https"})
        scope["client"] = None
        assert TransportGuardService().is_secure(scope, PROXIES) is False

    def test_redirect_target_keeps_host_path_and_query(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: the HTTPS address is the same address with https in front.
        """
        target = TransportGuardService().redirect_target("http://api.example:8080/v1/a?x=1")
        assert target == "https://api.example:8080/v1/a?x=1"

    @pytest.mark.parametrize("url", ["http://evil.example@bad/x", "http://a b/x", "ftp://a.example/x", "http:///x"])
    def test_redirect_target_refuses_odd_addresses(self, url):
        """
        @story US-SEC01-020
        In plain words: an address with odd host text is never turned into a redirect.
        """
        assert TransportGuardService().redirect_target(url) is None

    def test_default_link_settings_are_secure(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: the shipped settings use TLS for the database, cache and outside calls.
        """
        assert TransportGuardService().link_problems(SecuritySettings()) == []

    def test_weak_link_settings_are_named(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a plain database link, no Redis TLS or no outside-call check is named as a problem.
        """
        weak = SecuritySettings(database_ssl_mode="prefer", redis_tls=False, outside_tls_verify=False)
        assert len(TransportGuardService().link_problems(weak)) == 3

    def test_safe_host_check(self):
        """
        @story US-SEC01-020
        In plain words: only plain host text (with an optional port) is accepted for a redirect.
        """
        guard = TransportGuardService()
        assert guard.is_safe_host("api.example:8443") and not guard.is_safe_host("a.example/x@y")
