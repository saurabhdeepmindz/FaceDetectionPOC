"""
@file     libs/audit/services/test_audit_chain_service.py
@module   Audit and logging
@description
  Unit tests of AuditChainService: the row MAC and the daily seal (DR-18).
  In plain words: any change to an entry changes its MAC; any change to a day's entries changes the day's seal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/test_audit_chain_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-04
"""
import uuid
from datetime import UTC, date, datetime

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.services.audit_chain_service import AuditChainService

TENANT = uuid.UUID("aaaaaaaa-0000-0000-0000-000000000001")
WHEN = datetime(2026, 3, 1, 9, 30, tzinfo=UTC)


def _settings(key="test-only-audit-key-one"):
    return SecuritySettings(audit_hmac_key=SecretStr(key)) if key else SecuritySettings()


def _entry(**over):
    values = {"id": 1, "tenant_id": TENANT, "actor": "u-1", "action": "sign_in", "target": None,
              "result": "success", "details": {"ip": "10.0.0.1", "n": 2}, "created_at": WHEN, "row_mac": ""}
    values.update(over)
    return AuditLogModel(**values)


class TestAuditChainService:
    """
    @class TestAuditChainService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-04
    In plain words: the tests of this piece.
    """

    def test_mac_is_stable_hex_and_ignores_stored_mac_and_id(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the same entry always gives the same 64-character MAC; the stored MAC and the not yet known id play no part.
        """
        svc = AuditChainService(_settings())
        one = svc.link(None, _entry())
        assert one == svc.link(None, _entry(row_mac="x", id=None)) and len(one) == 64
        assert svc.row_mac(_entry()) == one

    @pytest.mark.parametrize("field,value", [
        ("tenant_id", uuid.uuid4()), ("actor", "u-2"), ("action", "refusal"), ("target", "k-1"),
        ("result", "failure"), ("details", {"ip": "10.0.0.2", "n": 2}),
        ("created_at", datetime(2026, 3, 1, 9, 30, 1, tzinfo=UTC)),
    ])
    def test_any_changed_field_changes_the_mac(self, field, value):
        """
        @tc -
        @story US-SEC01-018
        In plain words: every field of the entry is covered by the MAC.
        """
        svc = AuditChainService(_settings())
        assert svc.row_mac(_entry(**{field: value})) != svc.row_mac(_entry())

    def test_key_matters_and_missing_key_is_refused(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: another key gives another MAC; with no key set the service will not start (no default key).
        """
        assert AuditChainService(_settings("test-only-key-two")).row_mac(_entry()) != \
            AuditChainService(_settings()).row_mac(_entry())
        with pytest.raises(ValueError):
            AuditChainService(_settings(None))

    def test_time_zone_is_normalised_and_naive_time_refused(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the same moment in another zone gives the same MAC; a time with no zone is refused.
        """
        from datetime import timedelta, timezone
        svc = AuditChainService(_settings())
        other = WHEN.astimezone(timezone(timedelta(hours=5, minutes=30)))
        assert svc.row_mac(_entry(created_at=other)) == svc.row_mac(_entry())
        with pytest.raises(ValueError):
            svc.row_mac(_entry(created_at=datetime(2026, 3, 1, 9, 30)))

    def test_matches_accepts_good_and_refuses_changed_entry(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: an entry with its own MAC matches; after any edit it does not.
        """
        svc = AuditChainService(_settings())
        good = _entry(row_mac=svc.row_mac(_entry()))
        assert svc.matches(good)
        good.result = "failure"
        assert not svc.matches(good)

    def test_seal_changes_when_an_entry_is_changed_removed_added_or_moved(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the daily seal covers every entry's id and MAC, so a missing, extra or swapped entry shows.
        """
        svc, day = AuditChainService(_settings()), date(2026, 3, 1)
        rows = [_entry(id=i, row_mac=svc.row_mac(_entry(id=i, actor=f"u{i}", details={}))) for i in (1, 2, 3)]
        base = svc.seal(day, rows)
        assert svc.seal(day, list(reversed(rows))) == base
        assert svc.seal(day, rows[:2]) != base
        assert svc.seal(day, rows + [_entry(id=4, row_mac="ab" * 32)]) != base
        assert svc.seal(date(2026, 3, 2), rows) != base
        altered = [_entry(id=1, row_mac="cd" * 32)] + rows[1:]
        assert svc.seal(day, altered) != base
