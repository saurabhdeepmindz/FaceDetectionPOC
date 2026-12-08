"""
@file     libs/accounts/services/test_set_password_service.py
@module   Session and credentials
@description
  Unit tests of the set-password step.
  In plain words: purposes, order of the checks, history, audit.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/test_set_password_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-03
@contract C-LGN01-07
@owasp   A02 AC-SEC-LGN-01-14
"""
import asyncio

import pytest

from libs.accounts import LinkInvalidException, PasswordRejectedException, SetPasswordService
from libs.common import TenantScope
from tests.api.credential_kit import HASHER, NEW, OLD, CredentialKit


def _set(kit, value, password=NEW):
    return asyncio.run(_service(kit).set_password(value, password))


def _service(kit):
    return kit.setter


def _flow(kit, purpose):
    kit.check(kit.link(purpose))
    return kit.cookie


class TestSetPasswordService:
    """
    @class TestSetPasswordService
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-03
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: the unit tests of the set-password step.
    """

    def test_invitation_marks_the_link_used_and_keeps_the_flow_for_the_app(self):
        """@tc TC-LGN01-008-J01"""
        kit = CredentialKit()
        value = _flow(kit, "invitation")
        assert _set(kit, value) == {"next_step": "set_up_app"}
        assert kit.flow.read(value)["password_set"] is True
        assert all(r.used_at is not None for r in kit.links.rows.values())

    def test_a_combined_reset_leaves_the_link_open_until_the_app_is_registered(self):
        """@tc TC-LGN01-008-J02"""
        kit = CredentialKit()
        value = _flow(kit, "both")
        assert _set(kit, value) == {"next_step": "set_up_app"}
        assert all(r.used_at is None for r in kit.links.rows.values())

    def test_a_password_reset_ends_the_flow(self):
        """@tc TC-LGN01-008-J02"""
        kit = CredentialKit()
        value = _flow(kit, "reset")
        assert _set(kit, value) == {"next_step": "sign_in"} and kit.flow.read(value) is None

    def test_the_old_password_joins_the_history(self):
        """@tc TC-LGN01-008-J02"""
        kit = CredentialKit()
        _set(kit, _flow(kit, "reset"))
        hashes = asyncio.run(kit.history.last_hashes(kit.user.id))
        assert len(hashes) == 2 and any(HASHER.verify(OLD, h) for h in hashes)

    @pytest.mark.parametrize("bad", ["short1", "nodigitsatallhere", "123456789012", "password1234"])
    def test_a_broken_rule_is_rejected_and_nothing_changes(self, bad):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        value = _flow(kit, "reset")
        with pytest.raises(PasswordRejectedException):
            _set(kit, value, bad)
        assert HASHER.verify(OLD, kit.users.rows[kit.user.id].password_hash) and all(r.used_at is None for r in kit.links.rows.values())
        assert kit.audit.events == [] and kit.flow.read(value) is not None

    @pytest.mark.parametrize("value", [None, "", "short", "A" * 43])
    def test_an_ended_or_unknown_flow_is_the_link_refusal(self, value):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        with pytest.raises(LinkInvalidException):
            _set(kit, value)

    def test_a_removed_person_is_the_link_refusal(self):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        value = _flow(kit, "invitation")
        del kit.users.rows[kit.user.id]
        with pytest.raises(LinkInvalidException):
            _set(kit, value)

    def test_the_link_used_elsewhere_in_the_meantime_is_refused(self):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        value = _flow(kit, "invitation")
        for row in kit.links.rows.values():
            row.used_at = kit.clock.now_utc()
        with pytest.raises(LinkInvalidException):
            _set(kit, value)
        assert HASHER.verify(OLD, kit.users.rows[kit.user.id].password_hash)


class _Uow:
    """Runs the steps like the unit of work does and notes the scope; no rollback here (the PostgreSQL gate proves that)."""

    def __init__(self):
        self.runs = []

    async def run(self, scope, steps):
        self.runs.append((scope, len(steps)))
        return [await step("session") for step in steps]


class TestSetPasswordInOneUnitOfWork:
    """
    @class TestSetPasswordInOneUnitOfWork
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-03
    In plain words: with a unit of work the link, the hash and the history are written in one step of one transaction.
    """

    def _with_uow(self, kit, passwords=None):
        uow = _Uow()
        bound = []
        service = SetPasswordService(kit.flow, kit.passwords, kit.users, kit.links, kit.audit, kit.clock, uow,
                                     lambda session: (bound.append(session) or (kit.users, kit.links, passwords or kit.passwords)))
        return service, uow, bound

    def test_the_link_hash_and_history_go_through_one_step(self):
        """@tc TC-LGN01-008-J01"""
        kit = CredentialKit()
        value = _flow(kit, "invitation")
        service, uow, bound = self._with_uow(kit)
        assert asyncio.run(service.set_password(value, NEW)) == {"next_step": "set_up_app"}
        assert len(uow.runs) == 1 and uow.runs[0][1] == 1 and bound == ["session"]
        assert uow.runs[0][0] == TenantScope.platform_wide(str(kit.user.id))
        assert all(r.used_at is not None for r in kit.links.rows.values())

    def test_a_failure_in_the_store_step_is_not_hidden_and_writes_no_audit(self):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        value = _flow(kit, "reset")

        class Broken:
            async def check_new_password(self, user, password):
                return None

            async def store_new_password(self, user, password):
                raise RuntimeError("the store failed")

        service, uow, _ = self._with_uow(kit, Broken())
        with pytest.raises(RuntimeError):
            asyncio.run(service.set_password(value, NEW))
        assert kit.audit.events == [] and kit.flow.read(value) is not None

    def test_a_used_link_inside_the_step_is_the_link_refusal(self):
        """@tc TC-LGN01-008-S01"""
        kit = CredentialKit()
        value = _flow(kit, "invitation")
        for row in kit.links.rows.values():
            row.used_at = kit.clock.now_utc()
        service, _, _ = self._with_uow(kit)
        with pytest.raises(LinkInvalidException):
            asyncio.run(service.set_password(value, NEW))
