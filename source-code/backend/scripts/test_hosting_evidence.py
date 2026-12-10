"""
@file     scripts/test_hosting_evidence.py
@module   Privacy and data protection
@description  Tests of the hosting evidence script with stand-ins (no network): TLS version, refusal of TLS 1.1, certificate days, headers, database encryption, and that nothing secret is printed.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-010
@subtask  ST-API07-010-BE-02
"""
import datetime as dt
import ssl
from pathlib import Path

from scripts import hosting_evidence as ev

NOW = dt.datetime(2026, 12, 10, tzinfo=dt.UTC)


def _hs(version="TLSv1.3", refuses_old=True, not_after="Dec 10 00:00:00 2027 GMT"):
    def handshake(host, port, ctx):
        if ctx.maximum_version == ssl.TLSVersion.TLSv1_1 and refuses_old:
            raise ssl.SSLError("protocol version")
        return version, {"notAfter": not_after}
    return handshake


def _by(findings):
    return {f.check: f for f in findings}


class TestHostingEvidence:
    def test_modern_tls_old_tls_refused_and_long_certificate_pass(self):
        """@tc TC-API07-010-P01"""
        got = _by(ev.check_tls("h", handshake=_hs(), now=lambda: NOW))
        assert all(f.result == ev.PASS for f in got.values()) and len(got) == 3

    def test_an_old_tls_version_in_use_fails(self):
        """@tc TC-API07-010-S01"""
        got = _by(ev.check_tls("h", handshake=_hs(version="TLSv1.1"), now=lambda: NOW))
        assert got["TLS 1.2 or newer in use"].result == ev.FAIL

    def test_accepting_a_tls_1_1_connection_fails(self):
        """@tc TC-API07-010-S02"""
        got = _by(ev.check_tls("h", handshake=_hs(refuses_old=False), now=lambda: NOW))
        assert got["TLS 1.1 is refused"].result == ev.FAIL

    def test_a_certificate_near_its_end_fails(self):
        """@tc TC-API07-010-S03"""
        got = _by(ev.check_tls("h", handshake=_hs(not_after="Dec 20 00:00:00 2026 GMT"), now=lambda: NOW))
        assert got["Certificate valid for more than 14 more days"].result == ev.FAIL

    def test_a_connection_that_cannot_be_made_is_a_finding_not_a_crash(self):
        """@tc TC-API07-010-S04"""
        def broken(*a):
            raise OSError("no route")
        assert ev.check_tls("h", handshake=broken)[0].result == ev.FAIL

    def test_headers_are_checked_by_name(self):
        """@tc TC-API07-010-P02"""
        got = ev.check_headers("https://h/", fetch=lambda u: {"strict-transport-security": "max-age=1"})
        assert [f.result for f in got] == [ev.PASS, ev.FAIL]

    def test_database_encryption_is_read_from_the_server(self):
        """@tc TC-API07-010-P03"""
        assert ev.check_database(lambda sql: [(True, "TLSv1.3")])[0].result == ev.PASS
        assert ev.check_database(lambda sql: [(False, None)])[0].result == ev.FAIL

    def test_the_report_lists_what_only_the_provider_can_state_and_prints_no_secret(self):
        """@tc TC-API07-010-S05"""
        text = ev.render([ev.Finding("h", "c", ev.PASS)], dt.date(2026, 12, 10))
        assert text.count(ev.NEEDS) == len(ev.FROM_PROVIDER) and "Encryption at rest" in text
        source = Path(ev.__file__).read_text(encoding="utf-8")
        assert "FDAPI_EVIDENCE_DB_URL" in source and "postgresql" not in source.lower().replace("pg_stat_ssl", "")

    def test_an_address_without_https_is_refused(self):
        """@tc TC-API07-010-S06"""
        assert ev.main(["http://x"]) == 2
