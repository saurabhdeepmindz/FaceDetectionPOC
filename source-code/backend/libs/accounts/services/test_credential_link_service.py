"""
@file     libs/accounts/services/test_credential_link_service.py
@module   Session and credentials
@description
  Tests of CredentialLinkService.
  In plain words: one open invitation at a time, the value only once, only its hash stored.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-04
"""
import asyncio
import hashlib
import uuid

from libs.accounts.services.credential_link_service import CredentialLinkService
from libs.accounts.services.invitation_link_service import InvitationLinkService
from libs.accounts.services.test_invitation_link_service import MemoryLinks
from libs.common import FakeClock, SecureTokenService

USER = uuid.uuid4()


def kit():
    repo = MemoryLinks()
    return CredentialLinkService(InvitationLinkService(repo, SecureTokenService(), FakeClock())), repo


class TestCredentialLinkService:
    def test_create_invitation_returns_a_value_whose_hash_is_stored(self):
        """@tc TC-PLT01-003-S01"""
        svc, repo = kit()
        raw = asyncio.run(svc.create_invitation(USER))
        row = next(iter(repo.rows.values()))
        assert row.purpose == "invitation" and row.token_hash == hashlib.sha256(raw.encode()).hexdigest() and raw not in str(row.__dict__)

    def test_a_new_invitation_cancels_the_older_one(self):
        """@tc TC-PLT01-003-P01"""
        svc, repo = kit()
        asyncio.run(svc.create_invitation(USER))
        asyncio.run(svc.create_invitation(USER))
        assert sum(r.cancelled_at is None for r in repo.rows.values()) == 1

    def test_cancel_open_closes_all(self):
        """@tc TC-PLT01-003-P01"""
        svc, repo = kit()
        asyncio.run(svc.create_invitation(USER))
        assert asyncio.run(svc.cancel_open(USER)) == 1 and all(r.cancelled_at for r in repo.rows.values())
