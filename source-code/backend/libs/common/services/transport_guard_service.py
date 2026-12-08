"""
@file     libs/common/services/transport_guard_service.py
@module   Configuration and delivery
@description
  Configuration and delivery: encrypted transport and storage.
  In plain words: Configuration and delivery: encrypted transport and storage. Decides if a request is secure and builds the HTTPS address.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/transport_guard_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-02
"""
import re
from collections.abc import Sequence
from urllib.parse import urlsplit

from config.security_settings import SecuritySettings

SAFE_HOST = re.compile(r"[A-Za-z0-9.-]+(:\d{1,5})?")
SECURE_SCHEMES = ("https", "wss")
WEAK_DATABASE_MODES = ("prefer",)


class TransportGuardService:
    """
    @class TransportGuardService
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-02
    @owasp A02 AC-SEC-PLT-05
    In plain words: tells whether a request came over HTTPS (believing a proxy header only from listed proxies)
    and builds the HTTPS address for a redirect.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-02 | no contract | A02 AC-SEC-PLT-05
    """

    def is_secure(self, scope: dict, trusted_proxies: Sequence[str]) -> bool:
        """
        @method TransportGuardService.is_secure
        @story US-SEC01-020
        Step 1: secure when the link is TLS, or when a listed proxy says "https" in X-Forwarded-Proto.
        """
        if scope.get("scheme") in SECURE_SCHEMES:
            return True
        client = scope.get("client") or ("", 0)
        if client[0] not in trusted_proxies:
            return False
        forwarded = self._header(scope, b"x-forwarded-proto")
        return forwarded is not None and forwarded.split(",")[0].strip().lower() == "https"

    def redirect_target(self, url: str) -> str | None:
        """
        @method TransportGuardService.redirect_target
        @story US-SEC01-020
        The HTTPS address of a plain http address (same host, path and query), or None when the address
        is not plain http or the host text holds anything but letters, digits, dots, dashes and a port.
        """
        try:
            parts = urlsplit(url)
        except ValueError:
            return None
        if parts.scheme != "http" or not self.is_safe_host(parts.netloc):
            return None
        return parts._replace(scheme="https").geturl()

    def is_safe_host(self, host: str) -> bool:
        """
        @method TransportGuardService.is_safe_host
        @story US-SEC01-020
        True when the host text is only letters, digits, dots, dashes and an optional port.
        """
        return SAFE_HOST.fullmatch(host) is not None

    def link_problems(self, settings: SecuritySettings) -> list[str]:
        """
        @method TransportGuardService.link_problems
        @story US-SEC01-020
        Names each secure link setting that is weak: database mode, Redis TLS, outside call certificate check.
        """
        problems: list[str] = []
        if settings.database_ssl_mode in WEAK_DATABASE_MODES:
            problems.append("database link does not require TLS")
        if not settings.redis_tls:
            problems.append("cache link does not use TLS")
        if not settings.outside_tls_verify:
            problems.append("outside calls do not check certificates")
        return problems

    @staticmethod
    def _header(scope: dict, name: bytes) -> str | None:
        for key, value in scope.get("headers", []):
            if key.lower() == name:
                return value.decode("latin-1")
        return None
