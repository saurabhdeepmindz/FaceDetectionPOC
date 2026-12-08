"""
@file     libs/accounts/services/test_accepted_code_service.py
@module   Access control
@description  Tests of AcceptedCodeService.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-04
"""
import pytest

from libs.accounts.services.accepted_code_service import WINDOW_SECONDS, AcceptedCodeService
from libs.cache import InMemoryCacheStore


class TestAcceptedCodeService:
    def test_a_remembered_code_is_used_until_the_window_ends(self):
        """@tc TC-LGN01-002-S02"""
        store = InMemoryCacheStore()
        s = AcceptedCodeService(store)
        assert not s.was_used("u1", "123456")
        s.remember("u1", "123456")
        assert s.was_used("u1", "123456")
        store.now += WINDOW_SECONDS + 1
        assert not s.was_used("u1", "123456")

    def test_the_same_code_for_another_person_is_not_used(self):
        """@tc TC-LGN01-002-S02"""
        s = AcceptedCodeService(InMemoryCacheStore())
        s.remember("u1", "123456")
        assert not s.was_used("u2", "123456") and not s.was_used("u1", "654321")

    def test_claim_gives_one_winner(self):
        """@tc TC-LGN01-002-S02"""
        s = AcceptedCodeService(InMemoryCacheStore())
        assert [s.claim("u1", "123456") for _ in range(3)] == [True, False, False]

    def test_the_code_itself_is_not_in_the_stored_name(self):
        """@tc TC-LGN01-002-S02"""
        store = InMemoryCacheStore()
        AcceptedCodeService(store).remember("u1", "123456")
        assert all("123456" not in name for name in store._data)

    @pytest.mark.parametrize("user,code", [("", "123456"), ("u1", ""), ("u1", None)])
    def test_missing_user_or_code_is_refused(self, user, code):
        """@tc TC-LGN01-002-S02"""
        with pytest.raises(ValueError):
            AcceptedCodeService(InMemoryCacheStore()).was_used(user, code)

    def test_a_store_failure_is_raised(self):
        """@tc TC-LGN01-002-S02"""
        store = InMemoryCacheStore()
        store.fail = True
        with pytest.raises(ConnectionError):
            AcceptedCodeService(store).claim("u1", "123456")
