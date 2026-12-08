"""
@file     tests/security/test_audit_chain.py
@module   Audit and logging
@description
  Security tests of the audit log tamper rule (DR-18: row MAC plus daily seal) and of who may delete.
  In plain words: a changed or removed entry is found by the check; only the retention role can delete.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_audit_chain.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-09
"""
import asyncio
import uuid
from datetime import UTC, date, datetime, timedelta

import pytest
from pydantic import SecretStr

from config.security_settings import SecuritySettings
from libs.audit import (
    AuditChainService,
    AuditLogModel,
    AuditRetentionService,
    AuditVerifyService,
    FakeAsyncSession,
    InMemoryAuditWriter,
    MemoryAuditRepository,
    MemorySealStore,
)
from libs.audit.repositories.audit_log import AuditLogDatabaseRepository
from libs.common import FakeClock

TENANT = uuid.UUID("bbbbbbbb-0000-0000-0000-000000000002")
DAY = date(2026, 3, 1)
START = datetime(2026, 3, 1, tzinfo=UTC)
END = START + timedelta(days=1)
SETTINGS = SecuritySettings(audit_hmac_key=SecretStr("test-only-audit-key-two"), audit_retention_months=12)


def _run(coro):
    return asyncio.run(coro)


def _sealed_log(count=5):
    chain = AuditChainService(SETTINGS)
    repo, seals = MemoryAuditRepository(), MemorySealStore()
    for i in range(count):
        entry = AuditLogModel(tenant_id=TENANT, actor=f"user-{i}", action="sign_in", target=f"t-{i}",
                              result="success", details={"i": i}, created_at=START + timedelta(hours=i + 1),
                              row_mac="")
        entry.row_mac = chain.link(None, entry)
        _run(repo.append(entry))
    verify = AuditVerifyService(repo, chain, seals)
    _run(verify.seal_day(TENANT, DAY))
    return verify, repo


def _edit(field, value):
    def apply(rows):
        setattr(rows[2], field, value)
    return apply


def _remove(index):
    def apply(rows):
        rows.pop(index)
    return apply


class TestAuditChain:
    """
    @class TestAuditChain
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-09
    In plain words: tamper with the stored audit rows directly, then ask the check.
    """

    def test_clean_log_reports_nothing(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: with no tampering the check finds nothing (so a finding below is not noise).
        """
        verify, _ = _sealed_log()
        assert _run(verify.verify_chain(TENANT, START, END)) is None

    @pytest.mark.parametrize("tamper,reason", [
        (_edit("actor", "someone-else"), "mac_mismatch"),
        (_edit("result", "failure"), "mac_mismatch"),
        (_edit("details", {"i": 99}), "mac_mismatch"),
        (_edit("created_at", START + timedelta(hours=20)), "mac_mismatch"),
        (_edit("tenant_id", uuid.uuid4()), "missing"),
        (_remove(0), "missing"),
        (_remove(2), "missing"),
        (_remove(4), "missing"),
    ])
    def test_changed_or_removed_entry_detected(self, tamper, reason):
        """
        @tc TC-SEC01-018-S01
        @story US-SEC01-018
        @ac AC-SEC01-018-01
        In plain words: an entry changed in place, or removed from the start, middle or end of a sealed day, is found.
        """
        verify, repo = _sealed_log()
        tamper(repo.rows)
        found = _run(verify.verify_chain(TENANT, START, END))
        assert found is not None and found["reason"] == reason

    def test_entry_edited_with_a_guessed_mac_is_detected(self):
        """
        @tc TC-SEC01-018-S01
        @story US-SEC01-018
        @ac AC-SEC01-018-01
        In plain words: an attacker who edits a row and writes a MAC made with another key is still found.
        """
        verify, repo = _sealed_log()
        repo.rows[1].result = "failure"
        forged = AuditChainService(SecuritySettings(audit_hmac_key=SecretStr("test-only-attacker-key")))
        repo.rows[1].row_mac = forged.row_mac(repo.rows[1])
        assert _run(verify.verify_chain(TENANT, START, END))["entry_id"] == repo.rows[1].id

    def test_only_retention_role_can_delete(self):
        """
        @tc TC-SEC01-018-S01
        @story US-SEC01-018
        @ac AC-SEC01-018-01
        In plain words: the application's repository cannot delete audit rows; the retention one can, and only old ones.
        """
        cutoff = datetime(2025, 1, 1, tzinfo=UTC)
        app_side = AuditLogDatabaseRepository(FakeAsyncSession(), retention=False)
        with pytest.raises(PermissionError):
            _run(app_side.delete_before(cutoff))
        job_side = AuditLogDatabaseRepository(FakeAsyncSession(rowcount=3), retention=True)
        assert _run(job_side.delete_before(cutoff)) == 3
        assert not {"update", "delete", "remove", "save"} & {m for m in dir(MemoryAuditRepository) if not m.startswith("_")}
        retention = AuditRetentionService(MemoryAuditRepository(retention=False), InMemoryAuditWriter(),
                                          FakeClock(datetime(2027, 6, 1, tzinfo=UTC)), SETTINGS)
        with pytest.raises(PermissionError):
            _run(retention.purge_before(cutoff))
