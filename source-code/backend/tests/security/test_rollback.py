"""
@file     tests/security/test_rollback.py
@module   Input handling
@description
  Security test of multi-write actions: a failure at any step undoes every earlier write and the caller gets the standard error.
  In plain words: break every registered action at every step and see nothing was kept.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_rollback.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-06
@owasp   A04 AC-SEC-PLT-24
"""
import asyncio
import uuid
from types import SimpleNamespace

import pytest

from apps.control_panel.commands.unlock_account_command import UnlockAccountCommand
from libs.common import BaseApiException, RoleCode
from libs.database.services.unit_of_work_fakes import FakeSessionFactory
from libs.database.services.unit_of_work_service import UnitOfWorkService
from tests.security.multi_step_actions_register import MultiStepActionRegister

REGISTER = MultiStepActionRegister.default()


def _run(coro):
    return asyncio.run(coro)


class TestRollback:
    """
    @class TestRollback
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-06
    @owasp A04 AC-SEC-PLT-24
    In plain words: an action with several writes is all or nothing.
    """

    @pytest.mark.security
    def test_forced_failure_at_each_step_undoes_all(self):
        """
        @tc TC-SEC01-010-S02
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: for every registered multi-write action and every step of it, a failure at that step leaves
        nothing committed (every earlier write is undone), the transaction is rolled back once, and the caller gets
        the standard error without the inner text; with no failure all writes are committed in order.
        """
        actions = REGISTER.actions()
        assert len(actions) >= 3
        checked = 0
        for action in actions:
            scope, steps = action.build(None)
            factory = FakeSessionFactory()
            _run(UnitOfWorkService(factory).run(scope, steps))
            assert factory.committed == [f"step-{n}" for n in range(1, action.step_count + 1)], action.name
            assert (factory.commits, factory.rollbacks) == (1, 0)
            for failing in range(1, action.step_count + 1):
                scope, steps = action.build(failing)
                factory = FakeSessionFactory()
                with pytest.raises(BaseApiException) as caught:
                    _run(UnitOfWorkService(factory).run(scope, steps))
                assert factory.committed == [], f"{action.name}: step {failing} left writes behind"
                assert (factory.commits, factory.rollbacks) == (0, 1), action.name
                assert caught.value.http_status == 500 and "forced failure" not in str(caught.value.message), action.name
                checked += 1
        assert checked == sum(a.step_count for a in actions)

    @pytest.mark.security
    def test_a_deliberate_refusal_in_a_step_keeps_its_own_error_and_still_undoes_everything(self):
        """
        @tc TC-SEC01-010-S02
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        """
        from libs.common import ConflictException

        scope, steps = REGISTER.actions()[0].build(None)

        async def refusing(session):
            raise ConflictException()

        factory = FakeSessionFactory()
        with pytest.raises(ConflictException):
            _run(UnitOfWorkService(factory).run(scope, [*steps, refusing]))
        assert factory.committed == [] and factory.rollbacks == 1

    @pytest.mark.security
    def test_a_failed_unlock_is_not_audited_as_a_success(self):
        """
        @tc TC-SEC01-010-S02
        @story US-SEC01-010
        @ac AC-SEC01-010-02
        In plain words: the real UnlockAccountCommand on the real unit of work: when the reset write fails, the host sees
        an error, nothing is committed, and no audit entry says "unlocked".
        """
        user = SimpleNamespace(id=uuid.UUID(int=9), role_code=str(int(RoleCode.PLATFORM_SUPER_ADMIN)), tenant_id=None)

        class Users:
            async def get_by_username(self, name):
                return user

            async def reset_failures(self, user_id):
                raise RuntimeError("database down: inner detail")

        class Audit:
            rows: list = []

            async def record(self, **row):
                self.rows.append(row)

        audit, factory = Audit(), FakeSessionFactory()
        with pytest.raises(BaseApiException) as caught:
            _run(UnlockAccountCommand(Users(), audit, UnitOfWorkService(factory)).run("root"))
        assert "inner detail" not in str(caught.value.message) and audit.rows == []
        assert factory.committed == [] and factory.rollbacks == 1

    def test_the_register_holds_only_real_multi_write_actions(self):
        """
        @tc -
        @story US-SEC01-010
        In plain words: supporting test (no TC id): a name is used once and an action has at least two steps.
        """
        register = MultiStepActionRegister()
        register.add("one", 2, REGISTER.actions()[0].build)
        with pytest.raises(ValueError):
            register.add("one", 2, REGISTER.actions()[0].build)
        for bad in (1, 0, -1, True, "3", None):
            with pytest.raises(ValueError):
                register.add("bad", bad, REGISTER.actions()[0].build)  # type: ignore[arg-type]
