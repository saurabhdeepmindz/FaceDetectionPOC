"""
@file     apps/admin_api/routers/users/test_users_router.py
@module   Admin API
@description
  Tests of the account list and the unlock from it.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-11
@contract C-LGN01-03
@owasp   A01 AC-SEC-LGN-01-03
"""
import uuid
from datetime import UTC, datetime

from tests.api.reset_app_kit import OTHER, TENANT, ResetKit

SUPER, SUPPORT, ADMIN, VIEWER = 10001, 10002, 20001, 20002
NOW = datetime(2026, 12, 8, tzinfo=UTC)


def world():
    k = ResetKit()
    people = {
        "boss": k.person("boss@abc.example", ADMIN, TENANT), "v1": k.person("v1@abc.example", VIEWER, TENANT), "v2": k.person("v2@abc.example", VIEWER, TENANT),
        "far": k.person("far@xyz.example", VIEWER, OTHER), "other_admin": k.person("admin@xyz.example", ADMIN, OTHER),
        "root": k.person("root@dm.example", SUPER), "help": k.person("help@dm.example", SUPPORT),
    }
    return k, people


class TestListUsers:
    def test_a_tenant_administrator_sees_the_viewers_of_their_own_tenant_only(self):
        """@tc TC-LGN01-003-J10"""
        k, p = world()
        p["v2"].locked_at, p["v2"].failed_count = NOW, 5
        r = k.user_list(p["boss"])
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        assert [(i["username"], i["locked"], i["role"]) for i in r.json()["items"]] == [("v1@abc.example", False, "tenant_viewer"), ("v2@abc.example", True, "tenant_viewer")]
        assert all(set(i) == {"id", "username", "role", "status", "locked", "tenant_id"} for i in r.json()["items"])

    def test_a_super_administrator_sees_tenant_administrators_and_platform_users_but_not_themselves(self):
        """@tc TC-LGN01-003-J11"""
        k, p = world()
        names = {i["username"] for i in k.user_list(p["root"]).json()["items"]}
        assert names == {"boss@abc.example", "admin@xyz.example", "help@dm.example"}

    def test_a_viewer_sees_nobody_and_no_session_is_401(self):
        """@tc TC-LGN01-003-S10"""
        k, p = world()
        assert k.user_list(p["v1"]).json() == {"items": [], "read_only": False}
        assert k.user_list().status_code == 401

    def test_view_only_support_reads_the_list_and_is_told_it_is_read_only(self):
        """@tc TC-PLT04-014-J10"""
        k, p = world()
        r = k.user_list(p["help"]).json()
        assert r["read_only"] is True and {i["username"] for i in r["items"]} == {"boss@abc.example", "admin@xyz.example", "root@dm.example", "help@dm.example"}
        assert k.user_list(p["root"]).json()["read_only"] is False

    def test_view_only_support_cannot_change_anything(self):
        """@tc TC-PLT04-014-S10"""
        k, p = world()
        calls = [k.unlock_user(p["boss"].id, p["help"]), k.set_state(p["boss"].id, "disable", p["help"]), k.set_role(p["help"].id, "platform_super_admin", p["help"]),
                 k.remove_user(p["root"].id, p["help"]), k.invite({"username": "x@dm.example", "role": "platform_support"}, p["help"])]
        assert [c.status_code for c in calls] == [403, 403, 403, 403, 403]


class TestUnlockUser:
    def test_the_tenant_administrator_unlocks_a_viewer_and_it_is_audited_once(self):
        """@tc TC-LGN01-003-J12"""
        k, p = world()
        p["v1"].locked_at, p["v1"].failed_count = NOW, 5
        assert k.unlock_user(p["v1"].id, p["boss"]).json() == {"unlocked": True}
        assert p["v1"].locked_at is None and p["v1"].failed_count == 0
        k.unlock_user(p["v1"].id, p["boss"])
        assert k.audit.events.count(("unlocked", p["v1"].id)) == 1

    def test_the_super_administrator_unlocks_a_tenant_administrator(self):
        """@tc TC-LGN01-003-J13"""
        k, p = world()
        p["boss"].locked_at = NOW
        assert k.unlock_user(p["boss"].id, p["root"]).status_code == 200 and p["boss"].locked_at is None

    def test_anyone_else_is_403_and_audited_and_the_account_stays_locked(self):
        """@tc TC-LGN01-003-S11"""
        k, p = world()
        for target, who in (("far", "boss"), ("boss", "other_admin"), ("v1", "help"), ("v1", "v2"), ("boss", "boss")):
            p[target].locked_at = NOW
            assert k.unlock_user(p[target].id, p[who]).status_code == 403
            assert p[target].locked_at is not None
        assert [e for e in k.audit.events if e[0] == "unlocked"] == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 5

    def test_an_unknown_account_is_404_and_no_session_is_401(self):
        """@tc TC-LGN01-003-E10"""
        k, p = world()
        assert k.unlock_user(uuid.uuid4(), p["boss"]).status_code == 404
        assert k.unlock_user(p["v1"].id).status_code == 401


class TestDisableAndEnable:
    def test_the_tenant_administrator_disables_a_viewer_and_the_sessions_end_once(self):
        """@tc TC-LGN01-004-J10"""
        k, p = world()
        r = k.set_state(p["v1"].id, "disable", p["boss"])
        assert r.status_code == 200 and r.json() == {"status": "disabled"} and r.headers["cache-control"] == "no-store"
        assert p["v1"].status == "disabled" and k.sessions.ended == [p["v1"].id]
        assert k.set_state(p["v1"].id, "disable", p["boss"]).json() == {"status": "disabled"}
        assert k.audit.events.count(("disabled", p["v1"].id)) == 1 and k.sessions.ended == [p["v1"].id]

    def test_the_list_shows_the_disabled_state(self):
        """@tc TC-LGN01-004-J11"""
        k, p = world()
        k.set_state(p["v1"].id, "disable", p["boss"])
        states = {i["username"]: i["status"] for i in k.user_list(p["boss"]).json()["items"]}
        assert states == {"v1@abc.example": "disabled", "v2@abc.example": "active"}

    def test_enable_gives_back_active_and_a_clean_count_and_repeating_changes_nothing(self):
        """@tc TC-LGN01-004-J12"""
        k, p = world()
        p["v1"].password_changed_at = NOW
        k.set_state(p["v1"].id, "disable", p["boss"])
        p["v1"].locked_at, p["v1"].failed_count = NOW, 5
        assert k.set_state(p["v1"].id, "enable", p["boss"]).json() == {"status": "active"}
        assert p["v1"].status == "active" and p["v1"].locked_at is None and p["v1"].failed_count == 0
        k.set_state(p["v1"].id, "enable", p["boss"])
        assert k.audit.events.count(("enabled", p["v1"].id)) == 1

    def test_a_person_who_never_set_a_password_returns_to_invited(self):
        """@tc TC-LGN01-004-J13"""
        k, p = world()
        k.set_state(p["v1"].id, "disable", p["boss"])
        assert k.set_state(p["v1"].id, "enable", p["boss"]).json() == {"status": "invited"} and p["v1"].status == "invited"

    def test_enabling_an_active_person_changes_nothing(self):
        """@tc TC-LGN01-004-J14"""
        k, p = world()
        assert k.set_state(p["v2"].id, "enable", p["boss"]).status_code == 200
        assert p["v2"].status == "active" and [e for e in k.audit.events if e[0] == "enabled"] == []

    def test_the_super_administrator_disables_a_tenant_administrator(self):
        """@tc TC-LGN01-004-J15"""
        k, p = world()
        assert k.set_state(p["boss"].id, "disable", p["root"]).status_code == 200 and p["boss"].status == "disabled"

    def test_anyone_else_is_403_and_audited_and_nothing_changes(self):
        """@tc TC-LGN01-004-S10"""
        k, p = world()
        for action in ("disable", "enable"):
            for target, who in (("far", "boss"), ("boss", "other_admin"), ("v1", "help"), ("v1", "v2"), ("boss", "boss")):
                assert k.set_state(p[target].id, action, p[who]).status_code == 403
        assert all(p[n].status == "active" for n in p) and k.sessions.ended == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 10

    def test_an_unknown_account_is_404_and_no_session_is_401(self):
        """@tc TC-LGN01-004-E10"""
        k, p = world()
        assert k.set_state(uuid.uuid4(), "disable", p["boss"]).status_code == 404
        assert k.set_state(p["v1"].id, "disable").status_code == 401
        assert k.set_state(p["v1"].id, "enable").status_code == 401


class TestInvite:
    def test_the_tenant_administrator_invites_a_viewer_into_their_own_tenant(self):
        """@tc TC-TEN09-002-J10"""
        k, p = world()
        r = k.invite({"username": "  New.Viewer@ABC.example ", "role": "tenant_viewer"}, p["boss"])
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        body = r.json()
        assert set(body) == {"id", "username", "role", "status"} and body["username"] == "new.viewer@abc.example" and body["status"] == "invited"
        made = k.users.rows[uuid.UUID(body["id"])]
        assert made.tenant_id == TENANT and made.role_code == "20002" and made.status == "invited" and made.password_hash == "random-hash"
        assert len(k.invites) == 1 and k.invites[0][0] == "new.viewer@abc.example" and k.invites[0][1]
        assert ("invited", made.id) in k.audit.events
        assert [i["username"] for i in k.user_list(p["boss"]).json()["items"]].count("new.viewer@abc.example") == 1

    def test_the_super_administrator_invites_platform_users_without_a_tenant(self):
        """@tc TC-PLT04-002-J10"""
        k, p = world()
        for name, role in (("a@dm.example", "platform_support"), ("b@dm.example", "platform_super_admin")):
            r = k.invite({"username": name, "role": role}, p["root"])
            assert r.status_code == 201 and k.users.rows[uuid.UUID(r.json()["id"])].tenant_id is None

    def test_a_role_the_caller_may_not_invite_is_403_and_audited_and_nothing_is_made(self):
        """@tc TC-TEN09-002-S10"""
        k, p = world()
        before = len(k.users.rows)
        for who, role in (("boss", "tenant_admin"), ("boss", "platform_support"), ("boss", "platform_super_admin"), ("root", "tenant_viewer"), ("root", "tenant_admin"),
                          ("help", "tenant_viewer"), ("v1", "tenant_viewer"), ("boss", "nonsense")):
            assert k.invite({"username": "x@abc.example", "role": role}, p[who]).status_code == 403
        assert len(k.users.rows) == before and k.invites == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 8

    def test_an_address_in_use_is_409_and_a_mail_that_does_not_go_keeps_nothing(self):
        """@tc TC-TEN09-002-E10"""
        k, p = world()
        assert k.invite({"username": "V1@abc.example", "role": "tenant_viewer"}, p["boss"]).status_code == 409
        k.invite_mail_ok = False
        before = len(k.users.rows)
        assert k.invite({"username": "late@abc.example", "role": "tenant_viewer"}, p["boss"]).status_code == 503
        assert len(k.users.rows) == before and not any(e[0] == "invited" for e in k.audit.events)

    def test_a_bad_body_is_400_and_no_session_is_401(self):
        """@tc TC-TEN09-002-E11"""
        k, p = world()
        for body in ({"username": "not-an-address", "role": "tenant_viewer"}, {"username": "a b@x.example", "role": "tenant_viewer"}, {"username": "a@x.example"},
                     {"username": "a@x.example", "role": "tenant_viewer", "tenant_id": "x"}, {"username": 5, "role": "tenant_viewer"}):
            assert k.invite(body, p["boss"]).status_code in (400, 422)
        assert k.invite({"username": "a@x.example", "role": "tenant_viewer"}).status_code == 401


class TestRoleChange:
    def test_the_tenant_administrator_promotes_a_viewer_and_the_sessions_end(self):
        """@tc TC-TEN09-002-J11"""
        k, p = world()
        r = k.set_role(p["v1"].id, "tenant_admin", p["boss"])
        assert r.status_code == 200 and r.json() == {"role": "tenant_admin"} and p["v1"].role_code == "20001"
        assert k.sessions.ended == [p["v1"].id] and ("role_changed", p["v1"].id, "tenant_viewer", "tenant_admin") in k.audit.events

    def test_repeating_it_changes_and_audits_nothing(self):
        """@tc TC-TEN09-002-J12"""
        k, p = world()
        k.set_role(p["v1"].id, "tenant_admin", p["boss"])
        # the person is now an administrator: the tenant administrator no longer manages them
        assert k.set_role(p["v1"].id, "tenant_admin", p["boss"]).status_code == 403
        k.set_role(p["v2"].id, "tenant_viewer", p["boss"])
        assert len([e for e in k.audit.events if e[0] == "role_changed"]) == 1 and k.sessions.ended == [p["v1"].id]

    def test_the_super_administrator_moves_a_tenant_administrator_down_and_a_platform_user_up(self):
        """@tc TC-PLT04-005-J10"""
        k, p = world()
        assert k.set_role(p["boss"].id, "tenant_viewer", p["root"]).json() == {"role": "tenant_viewer"}
        assert k.set_role(p["help"].id, "platform_super_admin", p["root"]).json() == {"role": "platform_super_admin"}
        assert p["boss"].role_code == "20002" and p["help"].role_code == "10001"

    def test_a_role_of_the_other_side_or_an_unknown_role_or_anyone_else_is_403_and_audited(self):
        """@tc TC-TEN09-002-S11"""
        k, p = world()
        for target, who, role in (("v1", "boss", "platform_support"), ("help", "root", "tenant_viewer"), ("boss", "root", "platform_support"), ("v1", "boss", "nonsense"),
                                  ("far", "boss", "tenant_admin"), ("boss", "other_admin", "tenant_viewer"), ("v1", "help", "tenant_admin"), ("v1", "v2", "tenant_admin"), ("boss", "boss", "tenant_viewer")):
            assert k.set_role(p[target].id, role, p[who]).status_code == 403
        assert all(p[n].role_code == r for n, r in (("v1", "20002"), ("help", "10002"), ("boss", "20001"), ("far", "20002"))) and k.sessions.ended == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 9

    def test_an_unknown_account_is_404_and_no_session_is_401(self):
        """@tc TC-TEN09-002-E12"""
        k, p = world()
        assert k.set_role(uuid.uuid4(), "tenant_viewer", p["boss"]).status_code == 404
        assert k.set_role(p["v1"].id, "tenant_admin").status_code == 401


class TestInvitation:
    def _invited(self, k, p, who="boss", role="tenant_viewer"):
        r = k.invite({"username": "n@abc.example", "role": role}, p[who])
        assert r.status_code == 201
        k.invites.clear()
        return uuid.UUID(r.json()["id"])

    def test_send_again_gives_a_new_link_and_the_old_one_stops(self):
        """@tc TC-TEN09-003-J10"""
        k, p = world()
        uid = self._invited(k, p)
        first = [r for r in k.links.rows.values() if r.user_id == uid]
        r = k.invitation(uid, "resend", p["boss"])
        assert r.status_code == 200 and r.json() == {"sent": True} and r.headers["cache-control"] == "no-store"
        assert len(k.invites) == 1 and k.invites[0][0] == "n@abc.example"
        open_links = [x for x in k.links.rows.values() if x.user_id == uid and x.cancelled_at is None and x.used_at is None]
        assert len(open_links) == 1 and all(x.cancelled_at is not None for x in first)
        assert k.audit.events.count(("invite_resent", uid)) == 1

    def test_the_super_administrator_sends_again_to_a_tenant_administrator(self):
        """@tc TC-TEN09-003-J11"""
        k, p = world()
        p["boss"].status = "invited"
        assert k.invitation(p["boss"].id, "resend", p["root"]).status_code == 200 and len(k.invites) == 1

    def test_send_again_to_a_person_who_has_signed_in_is_409_and_sends_nothing(self):
        """@tc TC-TEN09-003-E10"""
        k, p = world()
        assert k.invitation(p["v1"].id, "resend", p["boss"]).status_code == 409 and k.invites == []

    def test_a_mail_that_does_not_go_is_503_and_the_old_link_still_works(self):
        """@tc TC-TEN09-003-E11"""
        k, p = world()
        uid = self._invited(k, p)
        k.invite_mail_ok = False
        assert k.invitation(uid, "resend", p["boss"]).status_code == 503
        assert len([x for x in k.links.rows.values() if x.user_id == uid and x.cancelled_at is None]) == 1
        assert not any(e[0] == "invite_resent" for e in k.audit.events)

    def test_cancel_removes_the_account_that_never_signed_in_and_audits_once(self):
        """@tc TC-TEN09-004-J10"""
        k, p = world()
        uid = self._invited(k, p)
        r = k.invitation(uid, "cancel", p["boss"])
        assert r.status_code == 200 and r.json() == {"cancelled": True} and uid not in k.users.rows
        assert k.audit.events.count(("invite_cancelled", uid)) == 1
        assert k.invitation(uid, "cancel", p["boss"]).status_code == 404

    def test_cancel_is_refused_for_a_person_who_has_signed_in_and_for_a_tenant_administrator(self):
        """@tc TC-TEN09-004-E10"""
        k, p = world()
        assert k.invitation(p["v1"].id, "cancel", p["boss"]).status_code == 409 and p["v1"].id in k.users.rows
        p["boss"].status = "invited"
        assert k.invitation(p["boss"].id, "cancel", p["root"]).status_code == 409 and p["boss"].id in k.users.rows

    def test_anyone_else_is_403_and_audited_and_nothing_changes(self):
        """@tc TC-TEN09-003-S10"""
        k, p = world()
        uid = self._invited(k, p)
        for action in ("resend", "cancel"):
            for who in ("other_admin", "help", "v2", "root"):
                assert k.invitation(uid, action, p[who]).status_code == 403
        assert uid in k.users.rows and k.invites == []
        assert len([e for e in k.audit.events if e[0] == "refused"]) == 8

    def test_an_unknown_account_is_404_and_no_session_is_401(self):
        """@tc TC-TEN09-003-E12"""
        k, p = world()
        assert k.invitation(uuid.uuid4(), "resend", p["boss"]).status_code == 404
        assert k.invitation(p["v1"].id, "resend").status_code == 401
        assert k.invitation(p["v1"].id, "cancel").status_code == 401
