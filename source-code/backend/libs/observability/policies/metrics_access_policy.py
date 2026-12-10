"""
@file     libs/observability/policies/metrics_access_policy.py
@module   Operations
@description
  Decides who may read the metrics text.
  In plain words: closed unless set: a call from a listed monitoring network, or one that carries the monitoring token, is let in; both unset means nobody; the token is compared in constant time.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-003
@subtask  ST-API06-003-BE-03
@owasp    A01 A05 AC-SEC-API-06-02
"""
import hmac
import ipaddress
from collections.abc import Iterable


class MetricsAccessPolicy:
    """
    @class MetricsAccessPolicy
    @story US-API06-003
    @subtask ST-API06-003-BE-03
    @owasp A01 A05 AC-SEC-API-06-02
    In plain words: `allows(address, authorization)` is true for an address inside a listed network or for `Bearer <token>`; a bad network entry is ignored (never opens the door).
    @dependencies none
    Class RTM: US-API06-003 | ST-API06-003-BE-03 | C-API06-03 | A01 A05 AC-SEC-API-06-02
    """

    def __init__(self, networks: Iterable[str] = (), token: str | None = None) -> None:
        self._networks = []
        for entry in networks:
            try:
                self._networks.append(ipaddress.ip_network(str(entry).strip(), strict=False))
            except ValueError:
                continue
        self._token = token or None

    def allows(self, address: str | None, authorization: str | None) -> bool:
        if self._token and authorization and authorization.startswith("Bearer "):
            if hmac.compare_digest(authorization[7:].encode("utf-8"), self._token.encode("utf-8")):
                return True
        if address:
            try:
                ip = ipaddress.ip_address(address)
            except ValueError:
                return False
            return any(ip in net for net in self._networks)
        return False
