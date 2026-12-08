"""
@file     tests/api/link_app_kit.py
@module   Session and credentials
@description
  One app with the link check route, for the API and security tests.
  In plain words: real services over in-memory stand-ins: links, cache and clock.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/link_app_kit.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-11
@contract C-LGN01-06
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.presenters.session_cookie_presenter import SessionCookiePresenter
from apps.admin_api.routers.auth.credential_links_router import build_credential_links_router
from libs.accounts import (
    FlowValueService,
    InvitationLinkRepository,
    InvitationLinkService,
    LinkCheckService,
)
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import FakeClock, SecureTokenService

USER = uuid.UUID("44444444-4444-4444-8444-444444444444")
URL = "/admin/v1/auth/link/check"


class MemoryLinks(InvitationLinkRepository):
    def __init__(self):
        self.rows = {}

    async def add(self, link):
        link.id = link.id or uuid.uuid4()
        self.rows[link.id] = link
        return link

    async def get_by_hash(self, token_hash):
        return next((r for r in self.rows.values() if r.token_hash == token_hash), None)

    async def cancel_open(self, user_id, now):
        n = 0
        for r in self.rows.values():
            if r.user_id == user_id and r.used_at is None and r.cancelled_at is None:
                r.cancelled_at, n = now, n + 1
        return n

    async def mark_used(self, link_id, now):
        r = self.rows.get(link_id)
        if r is None or r.used_at or r.cancelled_at or r.expires_at <= now:
            return False
        r.used_at = now
        return True


class LinkKit:
    """`issue(purpose)` makes a link the way the service does; `check(token)` calls the route."""

    def __init__(self, person_there=True):
        self.clock, self.links, self.store = FakeClock(datetime(2026, 12, 7, 10, tzinfo=UTC)), MemoryLinks(), InMemoryCacheStore()
        self.person_there = person_there
        self.issuer = InvitationLinkService(self.links, SecureTokenService(), self.clock)
        self.flow = FlowValueService(self.store, SecureTokenService())
        service = LinkCheckService(self.links, self._person, self.flow, RateLimitService(self.store), self.clock)
        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_credential_links_router(service, SessionCookiePresenter(None)))

    async def _person(self, user_id):
        return self.person_there

    def issue(self, purpose="invitation", user=USER):
        return asyncio.run(self.issuer.issue(user, purpose))

    def raw_row(self, user=USER):
        return [r for r in self.links.rows.values() if r.user_id == user]

    def check(self, token, **kw):
        return asyncio.run(self._call(token, **kw))

    async def _call(self, token, body=None):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="https://testserver") as c:
            return await c.post(URL, json={"token": token} if body is None else body)
