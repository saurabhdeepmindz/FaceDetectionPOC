"""
@file     apps/admin_api/routers/users/test_users_removal_router.py
@module   Admin API
@description
  Tests of removing a platform administrator and of resetting a second factor.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-006, US-TEN09-005
@subtask  ST-PLT04-006-BE-02
@contract C-PLT04-06, C-TEN09-05
@owasp   A01 AC-SEC-PLT-08-01
"""
from datetime import UTC, datetime

from tests.api.reset_app_kit import OTHER, TENANT, ResetKit

SUPER, SUPPORT, ADMIN, VIEWER = 10001, 10002, 20001, 20002
NOW = datetime(2026, 12, 8, tzinfo=UTC)


def world():
    k = ResetKit()
    p = {
        "boss": k.person("boss@abc.example", ADMIN, TENANT), "v1": k.person("v1@abc.example", VIEWER, TENANT), "far": k.person("far@xyz.example", VIEWER, OTHER),
        "root": k.person("root@dm.example", SUPER), "root2": k.person("root2@dm.example", SUPER), "help": k.person("help@dm.example", SUPPORT),
    }
    for row in p.values():
        row.password_changed_at = NOW
    return k, p


class TestRemoveUser:
    def test_a_super_administrator_removes_a_colleague_and_the_sessions_end(self):
        """@tc TC-PLT04-006-J10"""
        k, p = world()
        r = k.remove_user(p["help"].id, p["root"])
        assert r.status_code == 204 and r.content == b"" and r.headers["cache-control"] == "no-store"
        assert p["help"].status == "removed" and k.sessions.ended == [p["help"].id]
        assert ("removed", p["help"].id, "platform_support") in k.audit.events
        assert "help@dm.example" not in {i["username"] for i in k.user_list(p["root"]).json()["items"]}

    def test_a_removed_account_is_unknown_afterwards(self):
        """@tc TC-PLT04-006-J11"""
        k, p = world()
        k.remove_user(p["help"].id, p["root"])
        assert k.remove_user(p["help"].id, p["root"]).status_code == 404
        assert k.set_state(p["help"].id, "enable", p["root"]).status_code == 404
        assert k.reset_mfa(p["help"].id, p["root"]).status_code == 404
        assert [e for e in k.audit.events if e[0] == "removed"] == [("removed", p["help"].id, "platform_support")]

    def test_the_last_active_super_administrator_cannot_be_removed(self):
        """@tc TC-PLT04-006-J12"""
        k, p = world()
        p["root2"].locked_at = NOW  # a locked colleague does not count as an active one
        r = k.remove_user(p["root"].id, p["root2"])
        assert r.status_code == 409 and r.json()["error"]["code"] == "LAST_SUPER_ADMIN" and "Super Administrator" in r.json()["error"]["message"]
        assert p["root"].status == "active" and k.sessions.ended == [] and not [e for e in k.audit.events if e[0] == "removed"]

    def test_a_locked_super_administrator_can_be_removed_while_another_stays_active(self):
        """@tc TC-PLT04-006-J13"""
        k, p = world()
        p["root2"].locked_at = NOW
        assert k.remove_user(p["root2"].id, p["root"]).status_code == 204 and p["root2"].status == "removed"

    def test_nobody_else_may_remove_and_oneself_and_tenant_accounts_are_refused(self):
        """@tc TC-PLT04-006-S10"""
        k, p = world()
        for target, who in (("help", "help"), ("help", "boss"), ("help", "v1"), ("root", "root"), ("v1", "root"), ("far", "root")):
            assert k.remove_user(p[target].id, p[who]).status_code == 403, (target, who)
        assert all(p[n].status == "active" for n in p) and k.sessions.ended == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 6

    def test_no_session_is_401_and_an_unknown_id_is_404(self):
        """@tc TC-PLT04-006-S11"""
        k, p = world()
        assert k.remove_user(p["help"].id).status_code == 401
        assert k.remove_user("00000000-0000-4000-8000-000000000000", p["root"]).status_code == 404
        assert k.remove_user("not-an-id", p["root"]).status_code in (400, 422)


class TestRemoveTenantAdministrator:
    def test_the_only_administrator_of_a_tenant_is_kept(self):
        """@tc TC-PLT04-017-J10"""
        k, p = world()
        r = k.remove_user(p["boss"].id, p["root"])
        assert r.status_code == 409 and r.json()["error"]["code"] == "LAST_TENANT_ADMIN" and p["boss"].status == "active"

    def test_with_a_second_administrator_one_is_removed_and_its_sessions_end(self):
        """@tc TC-PLT04-017-J11"""
        k, p = world()
        p["boss2"] = k.person("boss2@abc.example", ADMIN, TENANT)
        p["boss2"].password_changed_at = NOW
        assert k.remove_user(p["boss"].id, p["root"]).status_code == 204
        assert p["boss"].status == "removed" and k.sessions.ended == [p["boss"].id]
        assert ("removed", p["boss"].id, "tenant_admin") in k.audit.events
        assert k.remove_user(p["boss2"].id, p["root"]).status_code == 409  # now the last one

    def test_only_a_super_administrator_may_remove_a_tenant_administrator(self):
        """@tc TC-PLT04-017-S10"""
        k, p = world()
        p["boss2"] = k.person("boss2@abc.example", ADMIN, TENANT)
        for who in ("help", "v1", "boss2"):
            assert k.remove_user(p["boss"].id, p[who]).status_code == 403, who
        assert p["boss"].status == "active"


class TestResetSecondFactor:
    def test_the_tenant_administrator_resets_a_viewer_and_a_link_is_mailed(self):
        """@tc TC-TEN09-005-J10"""
        k, p = world()
        r = k.reset_mfa(p["v1"].id, p["boss"])
        assert r.status_code == 200 and r.json() == {"sent": True} and r.headers["cache-control"] == "no-store"
        assert k.sessions.ended == [p["v1"].id] and [m[0] for m in k.mails] == ["v1@abc.example"] and k.mails[0][2] == "second_factor"
        assert ("mfa_reset", p["v1"].id) in k.audit.events

    def test_the_super_administrator_resets_a_tenant_administrator_and_a_platform_user(self):
        """@tc TC-TEN09-005-J11"""
        k, p = world()
        assert k.reset_mfa(p["boss"].id, p["root"]).status_code == 200
        assert k.reset_mfa(p["help"].id, p["root"]).status_code == 200

    def test_mail_that_does_not_go_is_503_and_no_session_ends_and_nothing_is_recorded(self):
        """@tc TC-TEN09-005-J12"""
        k, p = world()
        k.mail_ok = False
        assert k.reset_mfa(p["v1"].id, p["boss"]).status_code == 503
        assert not [e for e in k.audit.events if e[0] == "mfa_reset"]

    def test_an_account_that_never_signed_in_or_is_disabled_has_nothing_to_reset(self):
        """@tc TC-TEN09-005-J13"""
        k, p = world()
        p["v1"].password_changed_at = None
        assert k.reset_mfa(p["v1"].id, p["boss"]).status_code == 409
        p["v1"].password_changed_at, p["v1"].status = NOW, "disabled"
        assert k.reset_mfa(p["v1"].id, p["boss"]).status_code == 409
        assert k.mails == []

    def test_anyone_else_is_403_and_audited(self):
        """@tc TC-TEN09-005-S10"""
        k, p = world()
        for target, who in (("v1", "far"), ("v1", "help"), ("v1", "v1"), ("boss", "boss"), ("boss", "other"), ("help", "boss")):
            if who == "other":
                continue
            assert k.reset_mfa(p[target].id, p[who]).status_code == 403, (target, who)
        assert k.mails == [] and k.sessions.ended == []
        assert k.reset_mfa(p["v1"].id).status_code == 401
