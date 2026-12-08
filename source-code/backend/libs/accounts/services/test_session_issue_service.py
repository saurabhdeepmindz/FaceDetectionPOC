"""
@file     libs/accounts/services/test_session_issue_service.py
@module   Access control
@description
  Tests of SessionIssueService.
  In plain words: a session is made, the old one ends, no data in the values.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-05
@contract -
"""
import asyncio
import uuid

import pytest

from libs.accounts.policies.session_time_policy import SessionTimePolicy
from libs.accounts.services.session_issue_service import SessionIssueService
from libs.accounts.services.session_service import SessionService
from libs.common import FakeClock, SecureTokenService, UnauthorizedException
from tests.security.helpers.memory_session_repository import MemorySessionRepository

USER = uuid.UUID("22222222-2222-2222-2222-222222222222")


def _kit():
    repo = MemorySessionRepository()
    sessions = SessionService(repo, SecureTokenService(), SessionTimePolicy(), FakeClock())
    return SessionIssueService(sessions), sessions, repo


class TestSessionIssueService:
    def test_issues_a_session_that_validates(self):
        """@tc TC-LGN01-002-P01"""
        issue, sessions, _ = _kit()
        made = asyncio.run(issue.issue_session(USER))
        assert made["user_id"] == USER and asyncio.run(sessions.validate(made["access"])).user_id == USER

    def test_new_session_ends_the_old_one(self):
        """@tc TC-LGN01-002-J01"""
        issue, sessions, _ = _kit()
        old = asyncio.run(issue.issue_session(USER))
        new = asyncio.run(issue.issue_session(USER, previous_session_id=old["session_id"]))
        with pytest.raises(UnauthorizedException):
            asyncio.run(sessions.validate(old["access"]))
        assert asyncio.run(sessions.validate(new["access"])).id == new["session_id"]

    def test_values_are_opaque_random_text(self):
        """@tc TC-LGN01-002-S03"""
        issue, _, _ = _kit()
        made = asyncio.run(issue.issue_session(USER))
        assert str(USER) not in made["access"] + made["refresh"] and made["access"] != made["refresh"]

    def test_only_hashes_are_stored(self):
        """@tc TC-LGN01-002-S03"""
        issue, _, repo = _kit()
        made = asyncio.run(issue.issue_session(USER))
        row = repo.rows[made["session_id"]]
        assert made["access"] not in (row.access_hash, row.refresh_hash)

    def test_a_non_uuid_user_is_refused(self):
        """@tc TC-LGN01-002-S03"""
        issue, _, _ = _kit()
        with pytest.raises(TypeError):
            asyncio.run(issue.issue_session("not-a-uuid"))
