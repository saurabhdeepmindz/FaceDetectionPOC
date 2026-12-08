"""
@file     tests/postgres/test_tenant_journey_on_postgres.py
@module   Admin API
@description
  Whole-stack journey on PostgreSQL 16.
  In plain words: a first platform super administrator is seeded, opens the link, registers the app and signs in; creates a tenant; the first administrator of that tenant gets the mailed link and signs in; that administrator is refused when creating a tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-09
@contract C-PLT01-02
@owasp   A01 AC-SEC-PLT-05-01
"""
import asyncio
import base64
import os
import re
import sys
import uuid

import httpx
import pyotp
import pytest
from pydantic import SecretStr
from sqlalchemy import create_engine, text

from apps.admin_api.composition import MailComposition
from apps.admin_api.main import create_app
from config.security_settings import SecuritySettings
from libs.database import create_session_factory
from scripts.seed_platform_admin import seed

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
ROOT, FIRST = f"root-{MARK}@example.test", f"first-{MARK}@example.test"
PHRASE = "amber-Harbour-92-meadow"
BASE, FLOW, ACCESS = "/admin/v1/auth", "__Secure-fdapi_link", "__Secure-fdapi_access"
HEADERS = {"X-FDAPI-Console": "1"}


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _settings():
    return SecuritySettings(
        environment="test", secret_cipher_key=SecretStr(KEY), audit_hmac_key=SecretStr("a-long-audit-key-" + "x" * 20),
        platform_database_url=SecretStr(os.environ["FDAPI_PG_PLATFORM_URL"].strip()), smtp_host="mail.example.test",
        smtp_from="no-reply@example.test", console_base_url="https://console.example.test",
        password_hash_time_cost=1, password_hash_memory_kib=8, password_hash_parallelism=1)


class Mailbox:
    """Stands in for the mail server: keeps what the app tried to send."""

    def __init__(self):
        self.sent = []

    async def __call__(self, headers, body):
        self.sent.append((headers["To"], re.search(r"token=([^\s]+)", body).group(1)))


@pytest.fixture
def cleanup():
    yield
    owner = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
    with owner.begin() as c:
        users = [r[0] for r in c.execute(text("SELECT id FROM admin_users WHERE username IN (:a, :b)"), {"a": ROOT, "b": FIRST})]
        tenants = [r[0] for r in c.execute(text("SELECT id FROM tenants WHERE short_code = :s"), {"s": f"J{MARK[:6]}".upper()})]
        for u in users:
            for table in ("admin_sessions", "mfa_factors", "password_history", "invitation_links"):
                c.execute(text(f"DELETE FROM {table} WHERE user_id = :u"), {"u": str(u)})
            c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(u)})
        for t in tenants:
            c.execute(text("DELETE FROM tenant_limits WHERE tenant_id = :t"), {"t": str(t)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(t)})


async def _sign_up_from_link(client, token):
    """Link check, password, app registration; returns the access cookie value."""
    async def post(path, body=None, cookie=None):
        return await client.post(BASE + path, json=body, headers={**HEADERS, **({"Cookie": f"{FLOW}={cookie}"} if cookie else {})})

    checked = await post("/link/check", {"token": token})
    assert checked.status_code == 200, checked.text
    flow = checked.headers["set-cookie"].split("=", 1)[1].split(";", 1)[0]
    assert (await post("/password/set", {"new_password": PHRASE, "repeat_password": PHRASE}, flow)).status_code == 200
    setup = await post("/mfa/setup", None, flow)
    done = await post("/mfa/register", {"code": pyotp.TOTP(setup.json()["secret"]).now()}, flow)
    assert done.status_code == 200, done.text
    return next(v.split(";")[0].split("=", 1)[1] for v in done.headers.get_list("set-cookie") if v.startswith(ACCESS))


def _tenant_body():
    return {"name": f"Journey {MARK}", "short_code": f"J{MARK[:6]}".upper(), "primary_contact": "R. Menon", "delivery_type": "cloud_hosted", "region": "ap-south-1",
            "requests_per_minute": 60, "monthly_allowance": 300000, "admin_name": "Asha Rao", "admin_email": FIRST}


async def _journey():
    settings, box = _settings(), Mailbox()
    factory = create_session_factory(settings.platform_database_url.get_secret_value())
    link = await seed(settings, ROOT, factory)
    app = create_app(settings, factory=factory, mail=MailComposition(settings, box))
    seen = {}
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
        def cookie(value):
            return {"Cookie": f"{ACCESS}={value}", **HEADERS}

        root = await _sign_up_from_link(c, link.split("token=")[1])
        me = await c.get(BASE + "/me", headers=cookie(root))
        seen["root_me"] = me.json()
        made = await c.post("/admin/v1/tenants", json=_tenant_body(), headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-0001"})
        seen["created"] = (made.status_code, made.json())
        seen["replay"] = (await c.post("/admin/v1/tenants", json=_tenant_body(), headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-0001"})).json()
        seen["mails"] = list(box.sent)
        assert box.sent, seen["created"]
        first = await _sign_up_from_link(c, box.sent[0][1])
        seen["first_me"] = (await c.get(BASE + "/me", headers=cookie(first))).json()
        refused = await c.post("/admin/v1/tenants", json={**_tenant_body(), "short_code": f"K{MARK[:6]}".upper()}, headers={**cookie(first), "Idempotency-Key": f"key-{MARK}-0002"})
        seen["refused"] = refused.status_code
        tenant_id = made.json()["id"]
        seen["resend_after_accept"] = (await c.post(f"/admin/v1/tenants/{tenant_id}/invitation/resend", headers=cookie(root))).status_code
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as fresh:  # a client with no cookies
            seen["no_session"] = (await fresh.post("/admin/v1/tenants", json=_tenant_body(), headers={**HEADERS, "Idempotency-Key": f"key-{MARK}-0003"})).status_code
        out = await c.post(BASE + "/logout", headers=cookie(root))
        seen["logout"] = out.status_code
        seen["after_logout"] = (await c.get(BASE + "/me", headers=cookie(root))).status_code
    return seen


class TestTenantJourneyOnPostgres:
    """
    @class TestTenantJourneyOnPostgres
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-09
    In plain words: seed, sign in, create a tenant, the first administrator signs in from the mailed link, and the roles hold.
    """

    def test_the_whole_stack_journey(self, cleanup):
        """@tc TC-PLT01-002-P01"""
        seen = run(_journey())
        assert seen["root_me"] == {"role": "platform_super_admin"}
        status, body = seen["created"]
        assert status == 201 and body["invitation_sent"] is True and body["short_code"] == f"J{MARK[:6]}".upper()
        assert FIRST not in str(body) and seen["replay"] == body
        assert [to for to, _ in seen["mails"]] == [FIRST]
        assert seen["first_me"] == {"role": "tenant_admin"}
        assert seen["refused"] == 403 and seen["no_session"] == 401
        assert seen["resend_after_accept"] == 409
        assert seen["logout"] == 200 and seen["after_logout"] == 401
