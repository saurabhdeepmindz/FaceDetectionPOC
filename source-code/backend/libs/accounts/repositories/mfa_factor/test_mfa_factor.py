"""
@file     libs/accounts/repositories/mfa_factor/test_mfa_factor.py
@module   Access control
@description  Tests of the two reads and writes added for the sign-in: get_active and replace_factor.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-11
"""
import asyncio
import uuid

from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.repositories.mfa_factor import MfaFactorDatabaseRepository
from libs.accounts.repositories.session_fakes import FakeAsyncSession

USER = uuid.uuid4()


class TestMfaFactorSignIn:
    def test_get_active_asks_only_for_a_confirmed_factor(self):
        """@tc TC-LGN01-002-P01"""
        s = FakeAsyncSession(value=None)
        assert asyncio.run(MfaFactorDatabaseRepository(s).get_active(USER)) is None
        assert "confirmed_at IS NOT NULL" in s.last_sql()

    def test_replace_factor_resets_the_used_step_and_the_confirmation(self):
        """@tc TC-LGN01-002-J01"""
        old = MfaFactorModel(user_id=USER, secret_encrypted="v1.old", last_used_step=9, confirmed_at=object())
        s = FakeAsyncSession(value=old)
        out = asyncio.run(MfaFactorDatabaseRepository(s).replace_factor(USER, "v1.new"))
        assert out is old and old.secret_encrypted == "v1.new" and old.last_used_step is None and old.confirmed_at is None
