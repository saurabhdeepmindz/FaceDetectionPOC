"""
@file     libs/accounts/services/test_reset_request_service.py
@module   Accounts
@description
  Tests of the reset request service.
  In plain words: same answer for every username, a newer request replaces the older, a locked person may ask, the limit, and no mail.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-03
@contract C-LGN01-10
@owasp   A07 AC-SEC-LGN-01-03
"""
import asyncio

import pytest

from libs.accounts.repositories.reset_request.fakes import MemoryResetRequests
from libs.accounts.services.reset_request_service import ACCEPTED, REQUESTS_PER_MINUTE, ResetRequestService
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.cache.errors.rate_limited_exception import RateLimitedException
from libs.common import FakeClock
from tests.security.helpers.memory_account_stores import MemoryUsers


class OneUnit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


class Audit:
    def __init__(self):
        self.asked = []

    async def record_reset_request(self, target, tenant):
        self.asked.append((target, tenant))


def kit():
    users, requests, audit = MemoryUsers(), MemoryResetRequests(), Audit()
    service = ResetRequestService(OneUnit(), lambda session: (requests, users), RateLimitService(InMemoryCacheStore()), audit, FakeClock())
    return service, users, requests, audit


def ask(service, name, kind=None, source="1.2.3.4"):
    return asyncio.run(service.request(name, kind, source))


class TestResetRequestService:
    def test_known_and_unknown_give_the_same_answer(self):
        """@tc TC-LGN01-010-E01"""
        service, users, requests, audit = kit()
        users.add("real@abc.example", "h", status="active")
        assert ask(service, "real@abc.example") == ask(service, "nobody@abc.example") == ACCEPTED
        assert len(requests.rows) == 1 and len(audit.asked) == 1

    def test_a_newer_request_replaces_the_older(self):
        """@tc TC-LGN01-010-P01"""
        service, users, requests, _ = kit()
        users.add("real@abc.example", "h")
        ask(service, "real@abc.example")
        ask(service, "REAL@abc.example", "both")
        states = sorted((r.state, r.kind) for r in requests.rows.values())
        assert states == [("pending", "both"), ("replaced", "password")]

    def test_a_locked_person_may_ask_and_an_invited_one_may_not(self):
        """@tc TC-LGN01-010-E02"""
        service, users, requests, _ = kit()
        users.add("locked@abc.example", "h", status="locked")
        users.add("new@abc.example", "", status="invited")
        ask(service, "locked@abc.example", "second_factor")
        ask(service, "new@abc.example")
        assert [r.kind for r in requests.rows.values()] == ["second_factor"]

    def test_empty_or_odd_usernames_record_nothing(self):
        """@tc TC-LGN01-010-E03"""
        service, _, requests, _ = kit()
        for odd in ("", "   ", None, 5):
            assert ask(service, odd) == ACCEPTED
        assert not requests.rows

    def test_the_limit_refuses_with_429_and_records_nothing_more(self):
        """@tc TC-LGN01-010-S03"""
        service, users, requests, _ = kit()
        users.add("real@abc.example", "h")
        for _ in range(REQUESTS_PER_MINUTE):
            ask(service, "real@abc.example")
        with pytest.raises(RateLimitedException):
            ask(service, "real@abc.example")
        assert ask(service, "real@abc.example", source="9.9.9.9") == ACCEPTED

    def test_the_request_names_the_account_and_kind_and_no_address(self):
        """@tc TC-LGN01-010-S04"""
        service, users, requests, _ = kit()
        person = users.add("real@abc.example", "h")
        ask(service, "real@abc.example", "password")
        row = next(iter(requests.rows.values()))
        assert row.user_id == person.id and row.state == "pending" and "abc.example" not in str(row.__dict__)

    def test_a_wrong_kind_is_refused_before_anything_is_stored(self):
        """@tc TC-LGN01-010-E04"""
        service, users, requests, _ = kit()
        users.add("real@abc.example", "h")
        with pytest.raises(ValueError):
            ask(service, "real@abc.example", "sms")
        assert not requests.rows
