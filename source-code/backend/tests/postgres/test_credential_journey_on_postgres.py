"""
@file     tests/postgres/test_credential_journey_on_postgres.py
@module   Admin API
@description
  Runs the whole credential journey through the real app against PostgreSQL 16.
  In plain words: an invited person opens the link, sets a password, registers the app and is signed in; the same link cannot be used twice.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-018
@subtask  ST-LGN01-001-BE-14
@contract C-LGN01-06, C-LGN01-07
"""
import asyncio
import base64
import os
import sys
import uuid

import httpx
import pyotp
import pytest
from pydantic import SecretStr
from sqlalchemy import create_engine, text

from apps.admin_api.main import create_app
from config.security_settings import SecuritySettings
from libs.accounts import InvitationLinkDatabaseRepository, InvitationLinkService, PasswordHashService
from libs.common import ClockService, SecureTokenService
from libs.database import PerCallRepositoryService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
OLD, NEW = "violet-Lantern-47-river", "amber-Harbour-92-meadow"
BASE = "/admin/v1/auth"
FLOW, ACCESS = "__Secure-fdapi_link", "__Secure-fdapi_access"


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _settings():
    return SecuritySettings(environment="test", secret_cipher_key=SecretStr(KEY), audit_hmac_key=SecretStr("a-long-audit-key-" + "x" * 20),
                            platform_database_url=SecretStr(os.environ["FDAPI_PG_PLATFORM_URL"].strip()),
                            password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)


@pytest.fixture
def person():
    owner, user = create_engine(os.environ["FDAPI_PG_OWNER_URL"]), uuid.uuid4()
    hashed = PasswordHashService(_settings()).hash(OLD)
    with owner.begin() as c:
        c.execute(text("INSERT INTO admin_users (id, username, password_hash, role_code) VALUES (:i, :u, :h, '10001')"),
                  {"i": str(user), "u": f"journey-{MARK}@example.test", "h": hashed})
    yield user
    with owner.begin() as c:
        for table in ("admin_sessions", "mfa_factors", "password_history", "invitation_links"):
            c.execute(text(f"DELETE FROM {table} WHERE user_id = :u"), {"u": str(user)})
        c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(user)})


async def _journey(user):
    settings = _settings()
    factory = create_session_factory(settings.platform_database_url.get_secret_value())
    links = InvitationLinkService(PerCallRepositoryService(factory, InvitationLinkDatabaseRepository), SecureTokenService(), ClockService())
    token = await links.issue(user, "invitation")
    app = create_app(settings, factory=factory)
    seen = {}
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
        async def post(path, body=None, cookie=None):
            return await c.post(BASE + path, json=body, headers={"X-FDAPI-Console": "1", **({"Cookie": f"{FLOW}={cookie}"} if cookie else {})})

        checked = await post("/link/check", {"token": token})
        flow = checked.headers["set-cookie"].split("=", 1)[1].split(";", 1)[0]
        seen["check"] = (checked.status_code, checked.json())
        setting = await post("/password/set", {"new_password": NEW, "repeat_password": NEW}, flow)
        seen["set"] = setting.json()
        assert setting.status_code == 200, setting.text
        setup = await post("/mfa/setup", None, flow)
        assert setup.status_code == 200, setup.text
        secret = setup.json()["secret"]
        done = await post("/mfa/register", {"code": pyotp.TOTP(secret).now()}, flow)
        seen["register"] = (done.status_code, done.json())
        access = next(v.split(";")[0].split("=", 1)[1] for v in done.headers.get_list("set-cookie") if v.startswith(ACCESS))
        me = await c.get(BASE + "/me", headers={"Cookie": f"{ACCESS}={access}"})
        seen["me"] = (me.status_code, me.json())
        seen["again"] = (await post("/link/check", {"token": token})).status_code
    return seen


class TestCredentialJourneyOnPostgres:
    """
    @class TestCredentialJourneyOnPostgres
    @story US-LGN01-018
    @subtask ST-LGN01-001-BE-14
    In plain words: the mailed link to a signed-in session, on the real database, through the running app.
    """

    def test_the_link_leads_to_a_signed_in_session(self, person):
        """@tc TC-LGN01-018-P01"""
        seen = run(_journey(person))
        assert seen["check"] == (200, {"purpose": "invitation", "next_step": "set_password"})
        assert seen["set"] == {"next_step": "set_up_app"}
        assert seen["register"][0] == 200 and seen["register"][1]["role"] == "platform_super_admin"
        assert seen["me"] == (200, {"role": "platform_super_admin"})

    def test_the_same_link_cannot_be_used_twice(self, person):
        """@tc TC-LGN01-018-S01"""
        assert run(_journey(person))["again"] == 410
