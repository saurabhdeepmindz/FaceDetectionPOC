"""
@file     libs/audit/services/test_audit_verify_service.py
@module   Audit and logging
@description
  Unit tests of AuditVerifyService: row MAC check and daily seal check over in-memory stores.
  In plain words: a changed or removed entry is found and named; a clean log gives no finding.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/test_audit_verify_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-05
"""
import asyncio
import uuid
from datetime import UTC, date, datetime, timedelta

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.services.audit_chain_service import AuditChainService
from libs.audit.services.audit_store_fakes import MemoryAuditRepository, MemorySealStore
from libs.audit.services.audit_verify_service import AuditVerifyService

TENANT = uuid.UUID("aaaaaaaa-0000-0000-0000-000000000001")
DAY = date(2026, 3, 1)
START = datetime(2026, 3, 1, tzinfo=UTC)
END = START + timedelta(days=1)


def _run(coro):
    return asyncio.run(coro)


def _world(count=4):
    chain = AuditChainService(SecuritySettings(audit_hmac_key=SecretStr("test-only-audit-key-one")))
    repo, seals = MemoryAuditRepository(), MemorySealStore()
    for i in range(count):
        entry = AuditLogModel(tenant_id=TENANT, actor=f"u{i}", action="sign_in", target=None, result="success",
                              details={"n": i}, created_at=START + timedelta(hours=i + 1), row_mac="")
        entry.row_mac = chain.link(None, entry)
        _run(repo.append(entry))
    return AuditVerifyService(repo, chain, seals), repo, seals


class TestAuditVerifyService:
    """
    @class TestAuditVerifyService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    In plain words: the tests of this piece.
    """

    @pytest.mark.security
    def test_tc_sec01_018_s01(self):
        """
        @tc TC-SEC01-018-S01
        @story US-SEC01-018
        @ac AC-SEC01-018-01
        In plain words: a past entry that is changed or removed is found and named; a clean log gives none.
        """
        svc, repo, _ = _world()
        _run(svc.seal_day(TENANT, DAY))
        assert _run(svc.verify_chain(TENANT, START, END)) is None
        repo.rows[1].result = "failure"
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": 2, "reason": "mac_mismatch"}
        repo.rows[1].result = "success"
        removed = repo.rows.pop(2)
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": removed.id, "reason": "missing"}

    def test_first_broken_entry_is_reported(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: with two edits, the earlier entry is the one named.
        """
        svc, repo, _ = _world()
        repo.rows[3].actor, repo.rows[1].actor = "x", "y"
        assert _run(svc.verify_chain(TENANT, START, END))["entry_id"] == 2

    def test_added_entry_is_found_against_the_seal(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: an entry slipped into a sealed day is reported even when its MAC is internally right.
        """
        svc, repo, _ = _world(2)
        _run(svc.seal_day(TENANT, DAY))
        extra = AuditLogModel(tenant_id=TENANT, actor="e", action="lock", target=None, result="success",
                              details={}, created_at=START + timedelta(hours=9), row_mac="")
        extra.row_mac = svc._chain.link(None, extra)
        _run(repo.append(extra))
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": extra.id, "reason": "added"}

    def test_replayed_old_version_of_an_entry_is_found_against_the_seal(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: putting back an older, once valid MAC and content is caught by the seal.
        """
        svc, repo, _ = _world(2)
        old = AuditLogModel(tenant_id=TENANT, actor="old", action="sign_in", target=None, result="success",
                            details={"n": 0}, created_at=repo.rows[0].created_at, row_mac="")
        old.row_mac = svc._chain.link(None, old)
        _run(svc.seal_day(TENANT, DAY))
        repo.rows[0].actor, repo.rows[0].row_mac = old.actor, old.row_mac
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": 1, "reason": "replaced"}

    def test_fully_deleted_sealed_day_is_found(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: even when every entry of a sealed day is gone, the seal shows it.
        """
        svc, repo, _ = _world(2)
        _run(svc.seal_day(TENANT, DAY))
        repo.rows.clear()
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": 1, "reason": "missing"}

    def test_other_tenant_rows_are_not_read(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: an entry moved to another tenant fails the other tenant's check and, once sealed, the first one's.
        """
        svc, repo, _ = _world(2)
        _run(svc.seal_day(TENANT, DAY))
        other = uuid.uuid4()
        repo.rows[0].tenant_id = other
        assert _run(svc.verify_chain(other, START, END)) == {"entry_id": 1, "reason": "mac_mismatch"}
        assert _run(svc.verify_chain(TENANT, START, END)) == {"entry_id": 1, "reason": "missing"}

    def test_unsealed_day_still_gets_mac_check_and_naive_range_refused(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: with no seal yet, MACs are still checked; a range with no time zone is refused.
        """
        svc, _, _ = _world(1)
        assert _run(svc.verify_chain(TENANT, START, END)) is None
        with pytest.raises(ValueError):
            _run(svc.verify_chain(TENANT, datetime(2026, 3, 1), END))

    def test_seal_day_refuses_a_day_with_a_bad_entry_and_a_second_seal(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: a tampered entry is never sealed in; a day is sealed once.
        """
        svc, repo, _ = _world(2)
        repo.rows[0].target = "tampered"
        with pytest.raises(ValueError):
            _run(svc.seal_day(TENANT, DAY))
        repo.rows[0].target = None
        _run(svc.seal_day(TENANT, DAY))
        with pytest.raises(PermissionError):
            _run(svc.seal_day(TENANT, DAY))
