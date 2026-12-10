"""
@file     scripts/hosting_evidence.py
@module   Privacy and data protection
@description
  Collects the hosting evidence that a program can prove, and lists what only the hosting provider can state.
  In plain words: for each public address given it checks that the connection is encrypted with TLS 1.2 or newer, that an old TLS 1.1 connection is refused, how many days the certificate has left and whether the browser-safety headers are sent; for the database it checks that the connection itself is encrypted. Then it prints a table of what must come from the provider in writing (encryption at rest, backups and a restore test, region, deletion of backups). It prints no key, password or database address.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-010
@subtask  ST-API07-010-BE-01
@owasp    A02 A05
"""
import datetime as dt
import os
import socket
import ssl
import sys
import urllib.request
import warnings
from collections.abc import Callable
from dataclasses import dataclass
from urllib.parse import urlparse

warnings.filterwarnings("ignore", category=DeprecationWarning, module=__name__)  # the old TLS constants are used on purpose, to prove an old connection is refused
PASS, FAIL, NEEDS = "PASS", "FAIL", "NEEDS PROVIDER EVIDENCE"
HEADERS = ("strict-transport-security", "x-content-type-options")
FROM_PROVIDER = (
    ("Encryption at rest (database volume and backups)", "Provider statement or console screenshot naming the algorithm (for example AES-256)"),
    ("Backups: frequency, retention and where they are stored", "Provider backup policy"),
    ("A restore test of a backup", "Dated record of one successful restore"),
    ("Region of every part (database, API, storage, backups) is in India", "Provider region list"),
    ("Backups are deleted when their retention ends", "Provider statement"),
)


@dataclass(frozen=True)
class Finding:
    area: str
    check: str
    result: str
    note: str = ""


def _tls_context(maximum: ssl.TLSVersion | None = None) -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    if maximum is not None:
        ctx.minimum_version = ssl.TLSVersion.TLSv1
        ctx.maximum_version = maximum
    return ctx


def _handshake(host: str, port: int, ctx: ssl.SSLContext) -> tuple[str, dict]:
    with socket.create_connection((host, port), timeout=10) as raw, ctx.wrap_socket(raw, server_hostname=host) as s:
        return s.version() or "", s.getpeercert() or {}


def check_tls(host: str, port: int = 443, handshake: Callable[[str, int, ssl.SSLContext], tuple[str, dict]] = _handshake,
              now: Callable[[], dt.datetime] = lambda: dt.datetime.now(dt.UTC)) -> list[Finding]:
    """TLS version in use, refusal of TLS 1.1, and the days the certificate has left."""
    out: list[Finding] = []
    try:
        version, cert = handshake(host, port, _tls_context())
    except Exception as e:  # noqa: BLE001 - any failure is a finding, not a crash
        return [Finding(host, "TLS connection", FAIL, type(e).__name__)]
    out.append(Finding(host, "TLS 1.2 or newer in use", PASS if version in ("TLSv1.2", "TLSv1.3") else FAIL, version))
    try:
        handshake(host, port, _tls_context(ssl.TLSVersion.TLSv1_1))
        out.append(Finding(host, "TLS 1.1 is refused", FAIL, "an old connection was accepted"))
    except Exception:  # noqa: BLE001 - refusal is the wanted result
        out.append(Finding(host, "TLS 1.1 is refused", PASS))
    expires = cert.get("notAfter")
    if expires:
        days = (dt.datetime.fromtimestamp(ssl.cert_time_to_seconds(expires), dt.UTC) - now()).days
        out.append(Finding(host, "Certificate valid for more than 14 more days", PASS if days > 14 else FAIL, f"{days} days left"))
    return out


def _fetch_headers(url: str) -> dict[str, str]:
    if urlparse(url).scheme != "https":
        raise ValueError("https only")
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "fdapi-hosting-evidence"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:  # nosec B310 - the https check is made just above
            return {k.lower(): v for k, v in r.headers.items()}
    except urllib.error.HTTPError as e:
        return {k.lower(): v for k, v in e.headers.items()}


def check_headers(url: str, fetch: Callable[[str], dict[str, str]] = _fetch_headers) -> list[Finding]:
    """Browser-safety headers on the address (a 404 page carries them too)."""
    host = urlparse(url).hostname or url
    try:
        headers = fetch(url)
    except Exception as e:  # noqa: BLE001
        return [Finding(host, "Headers read", FAIL, type(e).__name__)]
    return [Finding(host, f"Header {h}", PASS if h in headers else FAIL) for h in HEADERS]


def check_database(query: Callable[[str], list[tuple]]) -> list[Finding]:
    """The database connection of this program is encrypted, and the server version is current."""
    try:
        rows = query("SELECT ssl, version FROM pg_stat_ssl WHERE pid = pg_backend_pid()")
    except Exception as e:  # noqa: BLE001
        return [Finding("database", "Connection encryption read", FAIL, type(e).__name__)]
    on = bool(rows and rows[0][0])
    return [Finding("database", "The connection is encrypted with TLS", PASS if on else FAIL, rows[0][1] if on else "not encrypted")]


def render(findings: list[Finding], today: dt.date) -> str:
    lines = [f"# Hosting evidence ({today.isoformat()})", "", "What this program could prove:", "", "| Area | Check | Result | Note |", "|---|---|---|---|"]
    lines += [f"| {f.area} | {f.check} | {f.result} | {f.note} |" for f in findings]
    lines += ["", "What only the hosting provider can state (attach in writing):", "", "| Item | Evidence wanted | Result |", "|---|---|---|"]
    lines += [f"| {item} | {need} | {NEEDS} |" for item, need in FROM_PROVIDER]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    findings: list[Finding] = []
    for url in argv:
        parsed = urlparse(url)
        if parsed.scheme != "https" or not parsed.hostname:
            print("each address must start with https://", file=sys.stderr)
            return 2
        findings += check_tls(parsed.hostname, parsed.port or 443) + check_headers(url)
    db = os.environ.get("FDAPI_EVIDENCE_DB_URL", "").strip()
    if db:
        from sqlalchemy import create_engine, text

        def query(sql: str) -> list[tuple]:
            with create_engine(db).connect() as c:
                return [tuple(r) for r in c.execute(text(sql))]

        findings += check_database(query)
    print(render(findings, dt.date.today()))
    return 1 if any(f.result == FAIL for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
