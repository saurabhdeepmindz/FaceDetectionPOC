"""
@file     libs/audit/ports/test_audit_writer_port.py
@module   Audit and logging
@description
  Tests of AuditAction and AuditWriterPort.
  In plain words: the action list is closed and a stand-in writer fits the port.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/ports/test_audit_writer_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-01
"""
import asyncio

from libs.audit.enums.audit_action_enum import AuditAction
from libs.audit.ports.audit_writer_port import AuditWriterPort


class _Writer:
    def __init__(self):
        self.entries = []

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        self.entries.append((actor, action, target, result, tenant_id, details))


class TestAuditWriterPort:
    """
    @class TestAuditWriterPort
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-01
    In plain words: the tests of this piece.
    """

    def test_action_list_is_the_one_in_the_lld(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: the actions are sign-in, refusal, lock, unlock, role change, key create, key revoke, admin action.
        """
        assert {a.value for a in AuditAction} == {
            "sign_in", "refusal", "lock", "unlock", "role_change", "key_create", "key_revoke", "admin_action",
        }
        assert AuditAction("lock") is AuditAction.LOCK

    def test_unknown_action_is_refused(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: a made-up action name cannot be turned into an AuditAction.
        """
        try:
            AuditAction("delete_everything")
        except ValueError:
            return
        raise AssertionError("expected ValueError")

    def test_a_stand_in_writer_works_through_the_port(self):
        """
        @tc -
        @story US-SEC01-018
        In plain words: any class with `record` can be used where the port is asked for.
        """
        writer: AuditWriterPort = _Writer()
        asyncio.run(writer.record("u1", AuditAction.SIGN_IN, None, "success"))
        assert writer.entries[0][1] is AuditAction.SIGN_IN
