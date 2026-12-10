"""
@file     tests/api/test_invitation_api.py
@module   Tenant administration
@description
  Tests of the first administrator's invitation.
  In plain words: the closing cases of the invitation story, through the real routes.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-06
"""
from libs.common import RoleCode
from tests.api.tenant_app_kit import TenantKit

VIEWER = {"X-Test-Role": str(int(RoleCode.VIEWER))}


def made(kit):
    r = kit.post()
    return r, kit.committed("tenant")[0].id, kit.committed("admin")[0][0]


class TestInvitationApi:
    """
    @class TestInvitationApi
    @story US-PLT01-003
    @subtask ST-PLT01-003-BE-06
    In plain words: the invitation goes out after the tenant is saved; it can be sent again until the password is set.
    """

    def test_invitation_sent_flag(self):
        """@tc TC-PLT01-003-J01"""
        k = TenantKit()
        r, _, _ = made(k)
        assert r.json()["invitation_sent"] is True and k.mails[0][0] == "asha@example.com"

    def test_not_sent_still_201(self):
        """@tc TC-PLT01-003-P01"""
        k = TenantKit(mail_ok=False)
        r, tenant_id, _ = made(k)
        assert r.status_code == 201 and r.json()["invitation_sent"] is False and k.committed("tenant")[0].id == tenant_id

    def test_resend_cancels_old_link(self):
        """@tc TC-PLT01-003-P01"""
        k = TenantKit()
        _, tenant_id, _ = made(k)
        r = k.resend(tenant_id)
        assert r.status_code == 200 and r.json() == {"invitation_sent": True}
        assert [m[1] for m in k.mails] == ["raw-1", "raw-2"] and k.mails[1][0] == "asha@example.com" and "raw-2" not in r.text

    def test_resend_after_accept_409(self):
        """@tc TC-PLT01-003-P01"""
        k = TenantKit()
        _, tenant_id, user_id = made(k)
        k.accepted.add(user_id)
        r = k.resend(tenant_id)
        assert r.status_code == 409 and r.json()["error"]["code"] == "ALREADY_ACCEPTED" and len(k.mails) == 1

    def test_mail_down_clear_result(self):
        """@tc TC-PLT01-003-S02"""
        k = TenantKit()
        _, tenant_id, _ = made(k)
        k.mail_ok = False
        r = k.resend(tenant_id)
        assert r.status_code == 200 and r.json() == {"invitation_sent": False}

    def test_resend_for_an_unknown_tenant_is_404(self):
        """@tc TC-PLT01-003-J01"""
        k = TenantKit()
        r = k.resend("11111111-1111-4111-8111-111111111111")
        assert r.status_code == 404 and k.mails == []

    def test_a_link_is_made_and_shown_once_without_a_mail(self):
        """@tc TC-PLT01-015-J01"""
        k = TenantKit()
        _, tenant_id, _ = made(k)
        r = k.link(tenant_id)
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        assert r.json() == {"link": "https://console.example.org/set-password?token=raw-2", "valid_days": 7}
        assert len(k.mails) == 1  # only the one sent at creation; the link itself was not mailed

    def test_the_link_is_audited_without_the_token(self):
        """@tc TC-PLT01-015-S01"""
        k = TenantKit()
        _, tenant_id, _ = made(k)
        k.link(tenant_id)
        entry = k.audits[-1]
        assert entry[3] == {"event": "invitation_link_shown"} and "raw-2" not in str(entry)

    def test_a_link_after_accept_is_409_and_for_a_non_super_role_403(self):
        """@tc TC-PLT01-015-S02"""
        k = TenantKit()
        _, tenant_id, user_id = made(k)
        assert k.link(tenant_id, headers=VIEWER).status_code == 403
        k.accepted.add(user_id)
        r = k.link(tenant_id)
        assert r.status_code == 409 and r.json()["error"]["code"] == "ALREADY_ACCEPTED"

    def test_a_link_for_an_unknown_tenant_is_404(self):
        """@tc TC-PLT01-015-P01"""
        assert TenantKit().link("11111111-1111-4111-8111-111111111111").status_code == 404
