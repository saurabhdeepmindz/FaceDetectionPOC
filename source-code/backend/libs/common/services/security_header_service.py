"""
@file     libs/common/services/security_header_service.py
@module   Configuration and delivery
@description
  The project header set of LLD section 6.5, for the API (both apps) and the console.
  In plain words: one place that says which security headers every response carries.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/security_header_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-01
"""
import re

from libs.common.policies.no_store_policy import NoStorePolicy

NONCE = re.compile(r"[A-Za-z0-9+/_=-]{8,128}")
COMMON = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
}
API_SET = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "Referrer-Policy": "no-referrer",
}
# The interactive API pages (Swagger and ReDoc) load their script and style from one public CDN and run one small inline start-up script,
# so only those two paths get a wider policy. Every other route keeps `default-src 'none'`. Nothing else is opened: no other host, no frames.
DOCS_PATHS = ("/docs", "/redoc")
DOCS_POLICY = (
    "default-src 'none'; script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; style-src https://cdn.jsdelivr.net https://fonts.googleapis.com 'unsafe-inline'; "
    "img-src 'self' data: https://fastapi.tiangolo.com https://cdn.redoc.ly; font-src https://fonts.gstatic.com; worker-src blob:; connect-src 'self'; "
    "frame-ancestors 'none'; base-uri 'none'"
)
CONSOLE_POLICY = (
    "default-src 'self'; script-src 'self' 'nonce-{n}'; style-src 'self' 'nonce-{n}'; img-src 'self' data:; "
    "connect-src 'self'{api}; object-src 'none'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'"
)


class SecurityHeaderService:
    """
    @class SecurityHeaderService
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-01
    @owasp A05 AC-SEC-PLT-25
    In plain words: builds the header set that is added to every response.
    @dependencies NoStorePolicy
    Class RTM: US-SEC01-021 | ST-SEC01-021-BE-01 | no contract | A05 AC-SEC-PLT-25
    """

    def __init__(self, policy: NoStorePolicy | None = None) -> None:
        self._policy = policy or NoStorePolicy()

    def headers_for(self, kind: str, path: str | None = None, nonce: str | None = None,
                    api_origin: str | None = None) -> dict[str, str]:
        """
        @method SecurityHeaderService.headers_for
        @story US-SEC01-021
        The project header set is added to every response. `kind` is "api" or "console" (console needs a
        nonce). `Cache-Control: no-store` is included unless `path` is a health route.
        """
        if kind == "api":
            headers = {**API_SET, **COMMON}
            if path in DOCS_PATHS:
                headers["Content-Security-Policy"] = DOCS_POLICY
        elif kind == "console":
            headers = {**self._console_set(nonce, api_origin), **COMMON}
        else:
            raise ValueError(f"unknown header kind: {kind!r}")
        if path is None or self._policy.applies(path):
            headers["Cache-Control"] = "no-store"
        return headers

    def _console_set(self, nonce: str | None, api_origin: str | None) -> dict[str, str]:
        if nonce is None or not NONCE.fullmatch(nonce):
            raise ValueError("the console header set needs a plain nonce")
        if api_origin is not None and not re.fullmatch(r"https?://[A-Za-z0-9.:-]+", api_origin):
            raise ValueError("the api origin is not a plain origin")
        policy = CONSOLE_POLICY.format(n=nonce, api=f" {api_origin}" if api_origin else "")
        return {"Content-Security-Policy": policy, "Referrer-Policy": "strict-origin-when-cross-origin"}
