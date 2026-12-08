"""
@file     libs/accounts/services/test_step_one_token_service.py
@module   Access control
@description  Tests of the step-1 value (a supporting test, no case id of its own).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-05
"""
import pytest

from libs.accounts.services.step_one_token_service import TTL_SECONDS, StepOneTokenService
from libs.cache import InMemoryCacheStore


class TestStepOneTokenService:
    def test_issue_then_consume_once(self):
        """@tc TC-LGN01-001-S01"""
        s = StepOneTokenService(InMemoryCacheStore())
        t = s.issue("user-1")
        assert len(t) == 43 and s.consume(t) == "user-1" and s.consume(t) is None

    def test_value_expires_after_five_minutes(self):
        """@tc TC-LGN01-001-S01"""
        store = InMemoryCacheStore()
        s = StepOneTokenService(store)
        t = s.issue("user-1")
        store.now += TTL_SECONDS + 1
        assert s.consume(t) is None

    @pytest.mark.parametrize("bad", [None, 5, "", "short", "x" * 44, "../etc/passwd" + "a" * 30])
    def test_malformed_value_is_unknown(self, bad):
        """@tc TC-LGN01-001-S01"""
        assert StepOneTokenService(InMemoryCacheStore()).consume(bad) is None

    def test_two_values_are_never_equal_and_a_store_failure_is_raised(self):
        """@tc TC-LGN01-001-S01"""
        store = InMemoryCacheStore()
        s = StepOneTokenService(store)
        assert s.issue("u") != s.issue("u")
        store.fail = True
        with pytest.raises(Exception):  # noqa: B017
            s.issue("u")
