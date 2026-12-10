"""
@file     tests/postgres/test_recovery_on_postgres.py
@module   Admin API
@description
  Recovery journey on PostgreSQL 16.
  In plain words: a signed-up tenant administrator forgets everything and asks for a reset of both; the same answer is given for an unknown name; the person cannot approve their own request; the super administrator approves (a double send makes one link); mail down leaves the request open; the link sets a new password and a new app and the old password and app stop working.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-06
@contract C-LGN01-10, C-LGN01-11
@owasp   A01 A07 AC-SEC-LGN-01-10
"""
import asyncio
import base64
import os
import re
import sys
import time
import uuid

import httpx
import pyotp
import pytest
from pydantic import SecretStr
from sqlalchemy import create_engine, text

from apps.admin_api.composition import BulkUploadsComposition, MailComposition
from apps.admin_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.employees import EnrollmentService
from libs.employees.repositories.employee.database import DatabaseEmployeeRepository
from libs.employees.repositories.face_template.database import DatabaseFaceTemplateRepository
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
)
from scripts.seed_platform_admin import seed
from scripts.unlock_super_admin import unlock as unlock_super_admin
from tests.security.helpers.memory_enrollment_kit import (
    Embedder,
    MemoryLog,
    OkDecoder,
    OkGate,
    OkLive,
    PolicyReader,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
KEY = base64.urlsafe_b64encode(bytes(range(32))).decode()
ROOT, FIRST = f"rroot-{MARK}@example.test", f"rfirst-{MARK}@example.test"
INVITEE = f"rinv-{MARK}@example.test"
INVITEE2 = f"rinv2-{MARK}@example.test"
OLD, NEW = "amber-Harbour-92-meadow", "violet-Canyon-47-lantern"
BASE, FLOW, ACCESS = "/admin/v1/auth", "__Secure-fdapi_link", "__Secure-fdapi_access"
HEADERS = {"X-FDAPI-Console": "1"}
SHORT = f"R{MARK[:6]}".upper()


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
    """Stands in for the mail server; `down` makes it fail."""

    def __init__(self):
        self.sent, self.down = [], False

    async def __call__(self, headers, body):
        if self.down:
            raise OSError("mail server down")
        self.sent.append((headers["To"], re.search(r"token=([^\s]+)", body).group(1)))


@pytest.fixture
def cleanup():
    yield
    owner = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
    with owner.begin() as c:
        users = [r[0] for r in c.execute(text("SELECT id FROM admin_users WHERE username IN (:a, :b, :c, :d)"), {"a": ROOT, "b": FIRST, "c": INVITEE, "d": INVITEE2})]
        tenants = [r[0] for r in c.execute(text("SELECT id FROM tenants WHERE short_code = :s"), {"s": SHORT})]
        for u in users:
            c.execute(text("DELETE FROM reset_requests WHERE user_id = :u OR approver_id = :u"), {"u": str(u)})
            for table in ("admin_sessions", "mfa_factors", "password_history", "invitation_links"):
                c.execute(text(f"DELETE FROM {table} WHERE user_id = :u"), {"u": str(u)})
            c.execute(text("DELETE FROM admin_users WHERE id = :u"), {"u": str(u)})
        for t in tenants:
            c.execute(text("DELETE FROM api_keys WHERE tenant_id = :t"), {"t": str(t)})
            for table in ("upload_job_photos", "upload_job_rows", "upload_jobs"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(t)})
            c.execute(text("DELETE FROM employees WHERE tenant_id = :t"), {"t": str(t)})
            c.execute(text("DELETE FROM sites WHERE tenant_id = :t"), {"t": str(t)})
            c.execute(text("DELETE FROM tenant_limits WHERE tenant_id = :t"), {"t": str(t)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(t)})


async def _use_link(app, token, phrase):
    """Link check, password, app registration on a fresh client; returns (access cookie, app secret)."""
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as client:
        async def post(path, body=None, cookie=None):
            return await client.post(BASE + path, json=body, headers={**HEADERS, **({"Cookie": f"{FLOW}={cookie}"} if cookie else {})})

        checked = await post("/link/check", {"token": token})
        assert checked.status_code == 200, checked.text
        flow = checked.headers["set-cookie"].split("=", 1)[1].split(";", 1)[0]
        assert (await post("/password/set", {"new_password": phrase, "repeat_password": phrase}, flow)).status_code == 200
        setup = (await post("/mfa/setup", None, flow)).json()
        done = await post("/mfa/register", {"code": pyotp.TOTP(setup["secret"]).now()}, flow)
        assert done.status_code == 200, done.text
        access = next(v.split(";")[0].split("=", 1)[1] for v in done.headers.get_list("set-cookie") if v.startswith(ACCESS))
        return access, setup["secret"]


async def _sign_in(app, password, secret):
    """Step one and step two on a fresh client, with the code of the next time step (the registration used up this one); returns (status of step one, status of step two or None)."""
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as client:
        one = await client.post(BASE + "/login", json={"username": FIRST, "password": password}, headers=HEADERS)
        if one.status_code != 200:
            return one.status_code, None
        two = await client.post(BASE + "/code", json={"code": pyotp.TOTP(secret).at(time.time() + 30)}, headers=HEADERS)
        return one.status_code, two.status_code


async def _sign_in_cookie(app, password, secret):
    """Both steps on a fresh client; returns (status of step one, status of step two, the new access cookie or None)."""
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as client:
        one = await client.post(BASE + "/login", json={"username": FIRST, "password": password}, headers=HEADERS)
        if one.status_code != 200:
            return one.status_code, None, None
        two = await client.post(BASE + "/code", json={"code": pyotp.TOTP(secret).at(time.time() + 30)}, headers=HEADERS)
        cookie = next((v.split(";")[0].split("=", 1)[1] for v in two.headers.get_list("set-cookie") if v.startswith(ACCESS)), None)
        return one.status_code, two.status_code, cookie


def _row(sql, **params):
    owner = create_engine(os.environ["FDAPI_PG_OWNER_URL"])
    with owner.begin() as c:
        return c.execute(text(sql), params).fetchall()


async def _journey():
    settings, box = _settings(), Mailbox()
    factory = create_session_factory(settings.platform_database_url.get_secret_value())
    link = await seed(settings, ROOT, factory)
    app = create_app(settings, factory=factory, mail=MailComposition(settings, box))
    # The enrolment pipeline with the real store (PostgreSQL) and stand-ins for the picture models (no model files exist yet).
    app.state.enrolment_pipeline = EnrollmentPipelineService(
        EnrolRequirementPolicy(PolicyReader()), CaptureStageService(OkDecoder(), OkGate(), OkLive()), Embedder(),
        EnrollmentService(UnitOfWorkService(factory), DatabaseEmployeeRepository(), DatabaseFaceTemplateRepository()), CallRecordService(MemoryLog()),
        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
    seen = {}
    root, _ = await _use_link(app, link.split("token=")[1], OLD)

    def cookie(value):
        return {"Cookie": f"{ACCESS}={value}", **HEADERS}

    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
        body = {"name": f"Recovery {MARK}", "short_code": SHORT, "primary_contact": "R. Menon", "delivery_type": "cloud_hosted", "region": "ap-south-1",
                "requests_per_minute": 60, "monthly_allowance": 300000, "admin_name": "Asha Rao", "admin_email": FIRST}
        assert (await c.post("/admin/v1/tenants", json=body, headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-0001"})).status_code == 201
    first, old_secret = await _use_link(app, box.sent[0][1], OLD)
    box.sent.clear()

    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
        seen["known"] = (lambda r: (r.status_code, r.json()))(await c.post(BASE + "/reset-requests", json={"username": FIRST, "kind": "both"}, headers=HEADERS))
        seen["unknown"] = (lambda r: (r.status_code, r.json()))(await c.post(BASE + "/reset-requests", json={"username": f"nobody-{MARK}@example.test"}, headers=HEADERS))
        seen["rows"] = [tuple(r) for r in _row("SELECT kind, state FROM reset_requests r JOIN admin_users u ON u.id = r.user_id WHERE u.username = :n", n=FIRST)]
        request_id = str(_row("SELECT r.id FROM reset_requests r JOIN admin_users u ON u.id = r.user_id WHERE u.username = :n AND r.state = 'pending'", n=FIRST)[0][0])
        listed = await c.get(f"{BASE}/reset-requests", headers=cookie(root))
        seen["list_root"] = [(i["id"], i["username"], i["kind"], i["role"]) for i in listed.json()["items"] if i["username"] == FIRST]
        seen["list_self"] = (await c.get(f"{BASE}/reset-requests", headers=cookie(first))).json()
        tenants = await c.get("/admin/v1/tenants?q=" + f"Recovery {MARK}", headers=cookie(root))
        seen["tenants"] = (tenants.status_code, tenants.json()["total"], [i["short_code"] for i in tenants.json()["items"]])
        seen["tenants_by_admin"] = (await c.get("/admin/v1/tenants", headers=cookie(first))).status_code
        seen["tenants_bad"] = (await c.get("/admin/v1/tenants?status=gone", headers=cookie(root))).status_code
        tenant_id = tenants.json()["items"][0]["id"]
        T = f"/admin/v1/tenants/{tenant_id}"
        d = await c.get(T, headers=cookie(root))
        seen["detail"] = (d.status_code, d.json()["status"], d.json()["limits"])
        seen["detail_admin"] = (await c.get(T, headers=cookie(first))).status_code
        seen["offboard_wrong"] = (await c.post(T + "/status", json={"reason": "Contract ended", "status": "offboarded", "confirm": "NOPE"}, headers=cookie(root))).status_code
        lim = await c.put(T + "/limits", json={"requests_per_minute": 90, "monthly_allowance": 400000}, headers=cookie(root))
        seen["limits"] = (lim.status_code, lim.json(), [tuple(r) for r in _row("SELECT requests_per_minute, monthly_allowance FROM tenant_limits WHERE tenant_id = :i", i=tenant_id)])
        seen["limits_bad"] = (await c.put(T + "/limits", json={"requests_per_minute": 0, "monthly_allowance": 5}, headers=cookie(root))).status_code
        seen["status_by_admin"] = (await c.post(T + "/status", json={"reason": "Contract ended", "status": "suspended"}, headers=cookie(first))).status_code
        seen["users_root"] = [(i["username"], i["role"], i["locked"]) for i in (await c.get("/admin/v1/users", headers=cookie(root))).json()["items"] if i["username"] == FIRST]
        _row("UPDATE admin_users SET locked_at = now(), failed_count = 5 WHERE username = :n RETURNING id", n=FIRST)
        seen["locked_before"] = [tuple(r) for r in _row("SELECT locked_at IS NOT NULL FROM admin_users WHERE username = :n", n=FIRST)]
        rid = _row("SELECT r.id FROM reset_requests r JOIN admin_users u ON u.id = r.user_id WHERE u.username = :n AND r.state = 'pending'", n=FIRST)[0][0]
        seen["unlock_self"] = (await c.post(f"{BASE}/reset-requests/{rid}/unlock", headers=cookie(first))).status_code
        seen["unlock"] = (await c.post(f"{BASE}/reset-requests/{rid}/unlock", headers=cookie(root))).json()
        seen["locked_after"] = [tuple(r) for r in _row("SELECT locked_at IS NOT NULL, failed_count FROM admin_users WHERE username = :n", n=FIRST)]
        _row("UPDATE admin_users SET locked_at = now(), failed_count = 5 WHERE username = :n RETURNING id", n=FIRST)
        uid = _row("SELECT id FROM admin_users WHERE username = :n", n=FIRST)[0][0]
        seen["users_locked"] = [(i["username"], i["locked"]) for i in (await c.get("/admin/v1/users", headers=cookie(root))).json()["items"] if i["username"] == FIRST]
        seen["unlock_user"] = (await c.post(f"/admin/v1/users/{uid}/unlock", headers=cookie(root))).json()
        seen["unlock_user_unknown"] = (await c.post(f"/admin/v1/users/{uuid.uuid4()}/unlock", headers=cookie(root))).status_code
        seen["users_after"] = [(i["username"], i["locked"]) for i in (await c.get("/admin/v1/users", headers=cookie(root))).json()["items"] if i["username"] == FIRST]
        seen["unlock_audit"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE action = 'unlock' AND target = (SELECT id::text FROM admin_users WHERE username = :n)", n=FIRST)]
        seen["request_id"] = request_id
        url = f"{BASE}/reset-requests/{request_id}/approve"
        seen["self"] = (await c.post(url, headers={**cookie(first), "Idempotency-Key": f"key-{MARK}-self1"})).status_code
        seen["no_session"] = (await httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver").post(url, headers={**HEADERS, "Idempotency-Key": f"key-{MARK}-anon1"})).status_code
        box.down = True
        seen["mail_down"] = (await c.post(url, headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-down1"})).status_code
        seen["after_down"] = [tuple(r) for r in _row("SELECT state FROM reset_requests WHERE id = :i", i=request_id)]
        box.down = False
        done = await c.post(url, headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-ok001"})
        again = await c.post(url, headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-ok001"})
        seen["approved"] = (done.status_code, done.json(), again.status_code, again.json())
        seen["other_key"] = (await c.post(url, headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-ok002"})).status_code
        seen["unknown_id"] = (await c.post(f"{BASE}/reset-requests/{uuid.uuid4()}/approve", headers={**cookie(root), "Idempotency-Key": f"key-{MARK}-ok003"})).status_code
        seen["admin_session_before"] = (await c.get(f"{BASE}/me", headers=cookie(first))).status_code
        made = await c.post("/admin/v1/keys", json={"label": f"Gate {MARK}", "scopes": ["recognize", "enroll"]}, headers=cookie(first))
        key = made.json()
        seen["key_made"] = (made.status_code, sorted(key), key["scopes"])
        seen["key_row"] = [tuple(r) for r in _row("SELECT tenant_id::text = :t, scopes::text, status, key_hash = encode(sha256(convert_to(:k, 'UTF8')), 'hex') FROM api_keys WHERE key_id = :i", t=tenant_id, k=key["key"], i=key["key_id"])]
        seen["key_stored_raw"] = [tuple(r) for r in _row("SELECT count(*) FROM api_keys WHERE key_hash = :k OR key_id = :k", k=key["key"])]
        listed_keys = (await c.get("/admin/v1/keys", headers=cookie(first))).json()["items"]
        seen["key_list"] = [(i["key_id"] == key["key_id"], i["status"]) for i in listed_keys]
        seen["key_by_platform"] = (await c.get("/admin/v1/keys", headers=cookie(root))).status_code
        seen["key_revoke"] = (await c.post(f"/admin/v1/keys/{key['key_id']}/revoke", headers=cookie(first))).json()
        seen["key_revoke_again"] = (await c.post(f"/admin/v1/keys/{key['key_id']}/revoke", headers=cookie(first))).status_code
        seen["key_after"] = [tuple(r) for r in _row("SELECT status, revoked_at IS NOT NULL FROM api_keys WHERE key_id = :i", i=key["key_id"])]
        seen["key_audit"] = [tuple(r) for r in _row("SELECT action FROM audit_log WHERE target = :i ORDER BY created_at, id", i=key["key_id"])]
        site = (await c.post("/admin/v1/sites", json={"name": f"Main gate {MARK}"}, headers={**cookie(first), "Idempotency-Key": f"key-{MARK}-site1"})).json()
        again = (await c.post("/admin/v1/sites", json={"name": f"Main gate {MARK}"}, headers={**cookie(first), "Idempotency-Key": f"key-{MARK}-site1"})).json()
        seen["site_made"] = (sorted(site), site["state"], site["employee_count"], site["site_id"] == again["site_id"], site["site_id"].startswith("grp_"))
        seen["site_rows"] = [tuple(r) for r in _row("SELECT count(*), min(name_key), min(state) FROM sites WHERE tenant_id::text = :t", t=tenant_id)]
        _row("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (gen_random_uuid(), :t, :g, 'e1', 'Test Person', '{}') RETURNING id", t=tenant_id, g=site["site_id"])
        seen["site_list"] = [(i["name"], i["employee_count"], i["state"]) for i in (await c.get("/admin/v1/sites", headers=cookie(first))).json()["items"]]
        seen["site_dup"] = (await c.post("/admin/v1/sites", json={"name": f"MAIN  gate {MARK}"}, headers={**cookie(first), "Idempotency-Key": f"key-{MARK}-site2"})).status_code
        seen["site_rename"] = (await c.patch(f"/admin/v1/sites/{site['site_id']}", json={"name": f"North gate {MARK}"}, headers=cookie(first))).json()["name"]
        seen["site_off"] = (await c.patch(f"/admin/v1/sites/{site['site_id']}", json={"state": "deactivated"}, headers=cookie(first))).json()["state"]
        seen["site_off_list"] = [(i["state"], i["employee_count"]) for i in (await c.get("/admin/v1/sites?state=deactivated", headers=cookie(first))).json()["items"]]
        seen["site_off_again"] = (await c.patch(f"/admin/v1/sites/{site['site_id']}", json={"state": "deactivated"}, headers=cookie(first))).status_code
        seen["site_on"] = (await c.patch(f"/admin/v1/sites/{site['site_id']}", json={"state": "active"}, headers=cookie(first))).json()["state"]
        seen["site_by_platform"] = (await c.get("/admin/v1/sites", headers=cookie(root))).status_code
        seen["site_row_after"] = [tuple(r) for r in _row("SELECT name, name_key, state FROM sites WHERE site_id = :i", i=site["site_id"])]
        seen["site_audit"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE target = :i AND action = 'admin_action'", i=site["site_id"])]
        emp = [tuple(r) for r in _row("SELECT id::text, updated_at::text FROM employees WHERE tenant_id::text = :t AND external_user_id = 'e1'", t=tenant_id)][0]
        _row("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) VALUES (gen_random_uuid(), :t, :e, 1, (SELECT array_fill(0.1::float4, ARRAY[512])::vector), 'm1', '{}', true) RETURNING id", t=tenant_id, e=emp[0])
        listed_emp = (await c.get("/admin/v1/employees?q=north%20gate", headers=cookie(first))).json()["items"]
        seen["emp_list"] = [(i["employee_id"], i["name"], i["group_name"], i["active"], i["has_face_data"], sorted(i)) for i in listed_emp]
        seen["emp_search_name"] = len((await c.get("/admin/v1/employees?q=test%20pers&state=active", headers=cookie(first))).json()["items"])
        seen["emp_search_wild"] = len((await c.get("/admin/v1/employees?q=%25", headers=cookie(first))).json()["items"])
        seen["emp_by_platform"] = (await c.get("/admin/v1/employees", headers=cookie(root))).status_code
        ver = listed_emp[0]["version"]
        edited = await c.put(f"/admin/v1/employees/{emp[0]}", json={"name": "Test Person Two", "group_id": site["site_id"], "custom_details": "Night shift", "version": ver}, headers=cookie(first))
        seen["emp_edit"] = (edited.status_code, edited.json()["name"], edited.json()["custom_details"], edited.json()["version"] != ver)
        seen["emp_edit_stale"] = (await c.put(f"/admin/v1/employees/{emp[0]}", json={"name": "Stale", "group_id": site["site_id"], "custom_details": "", "version": ver}, headers=cookie(first))).status_code
        seen["emp_edit_group"] = (await c.put(f"/admin/v1/employees/{emp[0]}", json={"name": "X Y", "group_id": "grp_nope", "custom_details": "", "version": edited.json()["version"]}, headers=cookie(first))).status_code
        seen["emp_off"] = (await c.patch(f"/admin/v1/employees/{emp[0]}", json={"state": "deactivated"}, headers=cookie(first))).json()["active"]
        seen["emp_row"] = [tuple(r) for r in _row("SELECT full_name, is_active, metadata->>'custom_details', (SELECT count(*) FROM face_templates WHERE employee_id = employees.id) FROM employees WHERE id::text = :i", i=emp[0])]
        seen["emp_on"] = (await c.patch(f"/admin/v1/employees/{emp[0]}", json={"state": "active"}, headers=cookie(first))).json()["active"]
        seen["emp_unknown"] = (await c.patch(f"/admin/v1/employees/{uuid.uuid4()}", json={"state": "active"}, headers=cookie(first))).status_code
        seen["emp_audit"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE target = :i AND action = 'admin_action'", i=emp[0])]
        photo = base64.b64encode(b"stand-in photo bytes").decode()
        enrol = {"employee_id": "e2", "name": "Photo Person", "group_id": site["site_id"], "custom_details": "Gate staff", "image": photo}
        made = await c.post("/admin/v1/employees", json=enrol, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0001"})
        again = await c.post("/admin/v1/employees", json=enrol, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0001"})
        seen["enrol"] = (made.status_code, made.json()["employee_id"], made.json()["has_face_data"], made.json()["custom_details"], again.status_code, again.json() == made.json())
        seen["enrol_dup"] = (await c.post("/admin/v1/employees", json=enrol, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0002"})).status_code
        seen["enrol_group"] = (await c.post("/admin/v1/employees", json={**enrol, "employee_id": "e3", "group_id": "grp_nope"}, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0003"})).status_code
        seen["enrol_platform"] = (await c.post("/admin/v1/employees", json=enrol, headers={**cookie(root), "Idempotency-Key": f"photo-{MARK}-0004"})).status_code
        seen["enrol_rows"] = [tuple(r) for r in _row("SELECT count(*), count(*) FILTER (WHERE is_current), max(version) FROM face_templates WHERE employee_id::text = :i", i=made.json()["id"])]
        swapped = await c.put(f"/admin/v1/employees/{made.json()['id']}/photo", json={"image": photo}, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0005"})
        seen["replace"] = (swapped.status_code, swapped.json()["has_face_data"], swapped.json()["name"], swapped.json()["custom_details"])
        seen["replace_rows"] = [tuple(r) for r in _row("SELECT count(*), count(*) FILTER (WHERE is_current), max(version) FROM face_templates WHERE employee_id::text = :i", i=made.json()["id"])]
        seen["replace_unknown"] = (await c.put(f"/admin/v1/employees/{uuid.uuid4()}/photo", json={"image": photo}, headers={**cookie(first), "Idempotency-Key": f"photo-{MARK}-0006"})).status_code
        seen["photo_audit"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE target = :i AND action = 'admin_action'", i=made.json()["id"])]
        seen["photo_stored"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE details::text LIKE :p", p="%" + photo[:12] + "%")]
        gid = site["site_id"]
        listing = f"employee_id,name,group\nb1,Bulk One,{gid}\nb2,Bulk Two,{gid}\nb3,=cmd|x,{gid}\nb4,Bulk Four,{gid}\n"
        files = [{"name": "b1.jpg", "image": photo}, {"name": "b2.png", "image": photo}, {"name": "b4.jpg", "image": photo}, {"name": "zz.jpg", "image": photo}]
        started = await c.post("/admin/v1/bulk-uploads", json={"list_csv": listing, "photos": files}, headers={**cookie(first), "Idempotency-Key": f"bulk-{MARK}-0001"})
        job = started.json()["job_id"]
        seen["bulk_start"] = (started.status_code, started.json()["state"], started.json()["total"], started.json()["refused"])
        seen["bulk_slots"] = [tuple(r) for r in _row("SELECT count(*), bool_or(sealed LIKE '%' || :p || '%') FROM upload_job_photos WHERE job_id::text = :j", j=job, p=photo[:12])]
        seen["bulk_foreign"] = (await c.get(f"/admin/v1/bulk-uploads/{job}", headers=cookie(root))).status_code
        worker = BulkUploadsComposition(settings, factory, None, pipeline_of=lambda: app.state.enrolment_pipeline).worker()
        steps = 0
        while await worker.run_once():
            steps += 1
        report = (await c.get(f"/admin/v1/bulk-uploads/{job}", headers=cookie(first))).json()
        seen["bulk_steps"] = steps
        seen["bulk_report"] = (report["state"], report["total"], report["processed"], report["accepted"], report["refused"], [(r["employee_id"], r["result"], r["reason_code"]) for r in report["rows"]])
        seen["bulk_slots_after"] = [tuple(r) for r in _row("SELECT count(*) FROM upload_job_photos WHERE job_id::text = :j", j=job)]
        seen["bulk_people"] = [tuple(r) for r in _row("SELECT e.external_user_id, (SELECT count(*) FROM face_templates f WHERE f.employee_id = e.id AND f.is_current) FROM employees e WHERE e.tenant_id::text = :t AND e.external_user_id LIKE 'b%' ORDER BY 1", t=tenant_id)]
        seen["bulk_audit"] = [tuple(r) for r in _row("SELECT count(*) FROM audit_log WHERE target = :j AND action = 'admin_action'", j=job)]
        seen["bulk_again"] = (await c.post("/admin/v1/bulk-uploads", json={"list_csv": listing, "photos": files}, headers={**cookie(first), "Idempotency-Key": f"bulk-{MARK}-0001"})).json()["job_id"] == job
        seen["suspend"] = (await c.post(T + "/status", json={"reason": "Contract ended", "status": "suspended"}, headers=cookie(root))).json()["status"]
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as other:
            seen["sign_in_suspended"] = (await other.post(BASE + "/login", json={"username": FIRST, "password": OLD}, headers=HEADERS)).status_code
        seen["suspend_again"] = (await c.post(T + "/status", json={"reason": "Contract ended", "status": "suspended"}, headers=cookie(root))).status_code
        seen["reactivate"] = (await c.post(T + "/status", json={"reason": "Contract ended", "status": "active"}, headers=cookie(root))).json()["status"]
        seen["admin_session_after"] = (await c.get(f"{BASE}/me", headers=cookie(first))).status_code
        again_in = await _sign_in_cookie(app, OLD, old_secret)
        seen["sign_in_reactivated"] = again_in[:2]
        seen["me_before_disable"] = (await c.get(f"{BASE}/me", headers=cookie(again_in[2]))).status_code
        seen["disable"] = (await c.post(f"/admin/v1/users/{uid}/disable", headers=cookie(root))).json()
        seen["disabled_row"] = [tuple(r) for r in _row("SELECT status FROM admin_users WHERE username = :n", n=FIRST)]
        seen["me_disabled"] = (await c.get(f"{BASE}/me", headers=cookie(again_in[2]))).status_code
        seen["open_sessions"] = [tuple(r) for r in _row("SELECT count(*) FROM admin_sessions WHERE revoked_at IS NULL AND user_id = :u", u=uid)]
        seen["list_disabled"] = [(i["username"], i["status"]) for i in (await c.get("/admin/v1/users", headers=cookie(root))).json()["items"] if i["username"] == FIRST]
        seen["disable_with_ended_session"] = (await c.post(f"/admin/v1/users/{uid}/disable", headers=cookie(first))).status_code
        seen["enable"] = (await c.post(f"/admin/v1/users/{uid}/enable", headers=cookie(root))).json()
        seen["enabled_row"] = [tuple(r) for r in _row("SELECT status FROM admin_users WHERE username = :n", n=FIRST)]
        seen["me_after_enable"] = (await c.get(f"{BASE}/me", headers=cookie(again_in[2]))).status_code
        seen["disable_audit"] = [tuple(r) for r in _row("SELECT details->>'event' FROM audit_log WHERE details->>'event' IN ('disabled', 'enabled') AND target = :t ORDER BY id", t=str(uid))]
        body = {"username": INVITEE.upper(), "role": "platform_support"}
        made = await c.post("/admin/v1/users", json=body, headers=cookie(root))
        seen["invite"] = (made.status_code, made.json().get("username"), made.json().get("status"))
        seen["invite_mail"] = [to for to, _ in box.sent[1:]]
        box.sent.pop()
        seen["invite_row"] = [tuple(r) for r in _row("SELECT role_code, status, tenant_id IS NULL FROM admin_users WHERE username = :n", n=INVITEE)]
        seen["invite_link"] = [tuple(r) for r in _row("SELECT count(*) FROM invitation_links l JOIN admin_users u ON u.id = l.user_id WHERE u.username = :n AND l.used_at IS NULL", n=INVITEE)]
        seen["invite_again"] = (await c.post("/admin/v1/users", json=body, headers=cookie(root))).status_code
        seen["invite_wrong_role"] = (await c.post("/admin/v1/users", json={"username": "x-" + INVITEE, "role": "tenant_viewer"}, headers=cookie(root))).status_code
        box.down = True
        seen["invite_mail_down"] = (await c.post("/admin/v1/users", json={"username": "down-" + INVITEE, "role": "platform_support"}, headers=cookie(root))).status_code
        box.down = False
        seen["invite_down_row"] = [tuple(r) for r in _row("SELECT count(*) FROM admin_users WHERE username = :n", n="down-" + INVITEE)]
        iid = _row("SELECT id FROM admin_users WHERE username = :n", n=INVITEE)[0][0]
        seen["role_change"] = (await c.post(f"/admin/v1/users/{iid}/role", json={"role": "platform_super_admin"}, headers=cookie(root))).json()
        seen["role_row"] = [tuple(r) for r in _row("SELECT role_code FROM admin_users WHERE username = :n", n=INVITEE)]
        seen["role_cross"] = (await c.post(f"/admin/v1/users/{iid}/role", json={"role": "tenant_viewer"}, headers=cookie(root))).status_code
        seen["role_audit"] = [tuple(r) for r in _row("SELECT details->>'event' FROM audit_log WHERE details->>'event' IN ('invited', 'role_changed') AND target = :t ORDER BY id", t=str(iid))]
        second = await c.post("/admin/v1/users", json={"username": INVITEE2, "role": "platform_support"}, headers=cookie(root))
        sid = second.json()["id"]
        box.sent.pop()
        seen["resend"] = (await c.post(f"/admin/v1/users/{sid}/invitation/resend", headers=cookie(root))).json()
        seen["resend_mail"] = [to for to, _ in box.sent[1:]]
        box.sent.pop()
        seen["resend_links"] = [tuple(r) for r in _row("SELECT count(*) FILTER (WHERE cancelled_at IS NULL), count(*) FROM invitation_links WHERE user_id = :u", u=sid)]
        box.down = True
        seen["resend_mail_down"] = (await c.post(f"/admin/v1/users/{sid}/invitation/resend", headers=cookie(root))).status_code
        box.down = False
        seen["resend_links_after_down"] = [tuple(r) for r in _row("SELECT count(*) FILTER (WHERE cancelled_at IS NULL), count(*) FROM invitation_links WHERE user_id = :u", u=sid)]
        seen["resend_signed_in"] = (await c.post(f"/admin/v1/users/{uid}/invitation/resend", headers=cookie(root))).status_code
        seen["cancel_signed_in"] = (await c.post(f"/admin/v1/users/{uid}/invitation/cancel", headers=cookie(root))).status_code
        seen["cancel_with_ended_session"] = (await c.post(f"/admin/v1/users/{uid}/invitation/cancel", headers=cookie(first))).status_code
        seen["cancel"] = (await c.post(f"/admin/v1/users/{sid}/invitation/cancel", headers=cookie(root))).json()
        seen["cancel_rows"] = [tuple(r) for r in _row("SELECT (SELECT count(*) FROM admin_users WHERE id = :u), (SELECT count(*) FROM invitation_links WHERE user_id = :u)", u=sid)]
        seen["cancel_again"] = (await c.post(f"/admin/v1/users/{sid}/invitation/cancel", headers=cookie(root))).status_code
        seen["invite_audit"] = [tuple(r) for r in _row("SELECT details->>'event' FROM audit_log WHERE details->>'event' IN ('invite_resent', 'invite_cancelled') AND target = :t ORDER BY id", t=sid)]
        seen["status_audit"] = [tuple(r) for r in _row("SELECT details->>'to', details->>'reason' FROM audit_log WHERE details->>'event' = 'tenant_status_changed' AND target = :i ORDER BY id", i=tenant_id)]
    seen["mails"] = [to for to, _ in box.sent]
    seen["state"] = [tuple(r) for r in _row("SELECT state FROM reset_requests WHERE id = :i", i=request_id)]
    _, new_secret = await _use_link(app, box.sent[0][1], NEW)
    seen["old_password"] = await _sign_in(app, OLD, new_secret)
    seen["old_app"] = await _sign_in(app, NEW, old_secret)
    seen["new_both"] = await _sign_in(app, NEW, new_secret)
    seen["link_again"] = None
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
        seen["link_again"] = (await c.post(BASE + "/link/check", json={"token": box.sent[0][1]}, headers=HEADERS)).status_code
    _row("UPDATE admin_users SET locked_at = now(), failed_count = 5 WHERE username = :n RETURNING id", n=ROOT)
    seen["host_unlock"] = (await unlock_super_admin(settings, ROOT, factory), await unlock_super_admin(settings, ROOT, factory), await unlock_super_admin(settings, FIRST, factory))
    seen["root_after"] = [tuple(r) for r in _row("SELECT locked_at IS NOT NULL, failed_count FROM admin_users WHERE username = :n", n=ROOT)]
    return seen


class TestRecoveryOnPostgres:
    """
    @class TestRecoveryOnPostgres
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-06
    In plain words: ask, approve once, use the link once, and the old password and the old app stop working.
    """

    def test_ask_approve_use_the_link_and_the_old_credentials_stop(self, cleanup):
        """@tc TC-LGN01-022-P01"""
        seen = run(_journey())
        assert seen["known"] == seen["unknown"] == (202, {"accepted": True}) and seen["rows"] == [("both", "pending")]
        assert seen["list_root"] == [(seen["request_id"], FIRST, "both", "tenant_admin")] and seen["list_self"] == {"items": []}
        assert seen["tenants"] == (200, 1, [SHORT]) and seen["tenants_by_admin"] == 403 and seen["tenants_bad"] == 400
        assert seen["self"] == 403 and seen["no_session"] == 401
        assert seen["mail_down"] == 503 and seen["after_down"] == [("pending",)]
        assert seen["approved"] == (200, {"approved": True}, 200, {"approved": True}) and seen["mails"] == [FIRST]
        assert seen["other_key"] == 409 and seen["unknown_id"] == 404 and seen["state"] == [("approved",)]
        assert seen["old_password"][0] == 401 and seen["old_app"] == (200, 401) and seen["new_both"] == (200, 200)
        assert seen["link_again"] == 410
        assert seen["detail"] == (200, "active", {"requests_per_minute": 60, "monthly_allowance": 300000}) and seen["detail_admin"] == 403
        assert (seen["suspend"], seen["suspend_again"], seen["reactivate"], seen["offboard_wrong"]) == ("suspended", 409, "active", 400)
        assert seen["limits"] == (200, {"requests_per_minute": 90, "monthly_allowance": 400000}, [(90, 400000)]) and seen["limits_bad"] == 400 and seen["status_by_admin"] == 403
        assert seen["status_audit"] == [("suspended", "Contract ended"), ("active", "Contract ended")]
        assert seen["locked_before"] == [(True,)] and seen["unlock_self"] == 401 and seen["unlock"] == {"unlocked": True} and seen["locked_after"] == [(False, 0)] and seen["unlock_audit"] == [(2,)]
        assert seen["host_unlock"] == (True, False, False) and seen["root_after"] == [(False, 0)]
        assert (seen["admin_session_before"], seen["admin_session_after"]) == (200, 401) and seen["users_root"] == [(FIRST, "tenant_admin", False)]
        assert seen["users_locked"] == [(FIRST, True)] and seen["unlock_user"] == {"unlocked": True} and seen["unlock_user_unknown"] == 404 and seen["users_after"] == [(FIRST, False)]
        assert seen["sign_in_suspended"] == 401 and seen["sign_in_reactivated"] == (200, 200) and seen["me_before_disable"] == 200
        assert seen["disable"] == {"status": "disabled"} and seen["disabled_row"] == [("disabled",)] and seen["me_disabled"] == 401 and seen["open_sessions"] == [(0,)]
        assert seen["list_disabled"] == [(FIRST, "disabled")] and seen["disable_with_ended_session"] == 401
        assert seen["enable"] == {"status": "active"} and seen["enabled_row"] == [("active",)] and seen["me_after_enable"] == 401
        assert seen["disable_audit"] == [("disabled",), ("enabled",)]
        assert seen["invite"] == (201, INVITEE, "invited") and seen["invite_mail"] == [INVITEE] and seen["invite_row"] == [("10002", "invited", True)] and seen["invite_link"] == [(1,)]
        assert seen["invite_again"] == 409 and seen["invite_wrong_role"] == 403 and seen["invite_mail_down"] == 503 and seen["invite_down_row"] == [(0,)]
        assert seen["role_change"] == {"role": "platform_super_admin"} and seen["role_row"] == [("10001",)] and seen["role_cross"] == 403 and seen["role_audit"] == [("invited",), ("role_changed",)]
        assert seen["resend"] == {"sent": True} and seen["resend_mail"] == [INVITEE2] and seen["resend_links"] == [(1, 2)] and seen["resend_mail_down"] == 503 and seen["resend_links_after_down"] == [(1, 2)]
        assert seen["resend_signed_in"] == 409 and seen["cancel_signed_in"] == 409 and seen["cancel_with_ended_session"] == 401
        assert seen["key_made"] == (201, ["key", "key_id", "label", "scopes"], ["enroll", "recognize"]) and seen["key_row"] == [(True, '["enroll", "recognize"]', "active", True)] and seen["key_stored_raw"] == [(0,)]
        assert seen["key_list"] == [(True, "active")] and seen["key_by_platform"] == 403 and seen["key_revoke"] == {"revoked": True} and seen["key_revoke_again"] == 409 and seen["key_after"] == [("revoked", True)]
        assert seen["key_audit"] == [("key_create",), ("key_revoke",)]
        assert seen["site_made"] == (["employee_count", "name", "site_id", "state"], "active", 0, True, True) and seen["site_rows"] == [(1, f"maingate{MARK}", "active")]
        assert seen["site_list"] == [(f"Main gate {MARK}", 1, "active")] and seen["site_dup"] == 409 and seen["site_rename"] == f"North gate {MARK}" and seen["site_off"] == "deactivated"
        assert seen["site_off_list"] == [("deactivated", 1)] and seen["site_off_again"] == 409 and seen["site_on"] == "active" and seen["site_by_platform"] == 403
        assert seen["site_row_after"] == [(f"North gate {MARK}", f"northgate{MARK}", "active")] and seen["site_audit"] == [(4,)]
        assert seen["emp_list"] == [("e1", "Test Person", f"North gate {MARK}", True, True, ["active", "custom_details", "employee_id", "group_id", "group_name", "has_face_data", "id", "name", "version"])]
        assert seen["emp_search_name"] == 1 and seen["emp_search_wild"] == 0 and seen["emp_by_platform"] == 403
        assert seen["emp_edit"] == (200, "Test Person Two", "Night shift", True) and seen["emp_edit_stale"] == 409 and seen["emp_edit_group"] == 400 and seen["emp_off"] is False
        assert seen["emp_row"] == [("Test Person Two", False, "Night shift", 1)] and seen["emp_on"] is True and seen["emp_unknown"] == 404 and seen["emp_audit"] == [(3,)]
        assert seen["enrol"] == (201, "e2", True, "Gate staff", 201, True) and seen["enrol_dup"] == 409 and seen["enrol_group"] == 400 and seen["enrol_platform"] == 403
        assert seen["enrol_rows"] == [(1, 1, 1)] and seen["replace"] == (200, True, "Photo Person", "Gate staff") and seen["replace_rows"] == [(2, 1, 2)]
        assert seen["replace_unknown"] == 404 and seen["photo_audit"] == [(2,)] and seen["photo_stored"] == [(0,)]
        assert seen["bulk_start"] == (201, "queued", 5, 2) and seen["bulk_slots"] == [(3, False)] and seen["bulk_foreign"] == 403 and seen["bulk_steps"] == 3
        assert seen["bulk_report"] == ("done", 5, 5, 3, 2, [("b1", "accepted", None), ("b2", "accepted", None), ("b3", "refused", "LIST_ROW_INVALID"), ("b4", "accepted", None), ("zz", "refused", "PHOTO_WITHOUT_ROW")])
        assert seen["bulk_slots_after"] == [(0,)] and seen["bulk_people"] == [("b1", 1), ("b2", 1), ("b4", 1)] and seen["bulk_audit"] == [(2,)] and seen["bulk_again"] is True
        assert seen["cancel"] == {"cancelled": True} and seen["cancel_rows"] == [(0, 0)] and seen["cancel_again"] == 404 and seen["invite_audit"] == [("invite_resent",), ("invite_cancelled",)]
