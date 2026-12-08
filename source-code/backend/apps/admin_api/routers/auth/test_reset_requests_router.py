"""
@file     apps/admin_api/routers/auth/test_reset_requests_router.py
@module   Admin API
@description
  Tests of the reset request and approval routes.
  In plain words: same 202 for every username, validation, the limit, the named approver only, one link for a double send, mail down, and no cache.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-01
@contract C-LGN01-10, C-LGN01-11
@owasp   A01 A07 AC-SEC-LGN-01-10
"""
import uuid

from tests.api.reset_app_kit import OTHER, TENANT, ResetKit

ADMIN, VIEWER, SUPER = 20001, 20002, 10001


def trio():
    k = ResetKit()
    boss, viewer = k.person("boss@abc.example", ADMIN, TENANT), k.person("view@abc.example", VIEWER, TENANT)
    return k, boss, viewer


class TestRequestRoute:
    def test_known_and_unknown_username_give_the_same_202(self):
        """@tc TC-LGN01-010-J01"""
        k, _, viewer = trio()
        a, b = k.ask("view@abc.example"), k.ask("nobody@abc.example")
        assert (a.status_code, a.json()) == (b.status_code, b.json()) == (202, {"accepted": True})
        assert a.headers["cache-control"] == "no-store" and len(k.requests.rows) == 1

    def test_the_kind_is_recorded_and_a_wrong_one_is_400(self):
        """@tc TC-LGN01-010-J02"""
        k, _, viewer = trio()
        assert k.ask("view@abc.example", "second_factor").status_code == 202 and k.open_request(viewer).kind == "second_factor"
        assert k.ask("view@abc.example", "sms").status_code == 400

    def test_a_bad_username_is_400_and_nothing_is_saved(self):
        """@tc TC-LGN01-010-E03"""
        k, _, _ = trio()
        for bad in ("", "a" * 255, 7, None):
            assert k.ask(bad).status_code == 400
        assert not k.requests.rows

    def test_past_the_limit_the_answer_is_429(self):
        """@tc TC-LGN01-010-S03"""
        k, _, _ = trio()
        codes = [k.ask("view@abc.example").status_code for _ in range(7)]
        assert codes[:5] == [202] * 5 and codes[5:] == [429, 429]

    def test_no_mail_is_sent_by_a_request(self):
        """@tc TC-LGN01-010-S04"""
        k, _, _ = trio()
        k.ask("view@abc.example")
        assert k.mails == [] and not k.links.rows


class TestApproveRoute:
    def test_the_named_approver_approves_and_one_link_is_mailed(self):
        """@tc TC-LGN01-011-J01"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        r = k.approve(request.id, boss)
        assert r.status_code == 200 and r.json() == {"approved": True} and r.headers["cache-control"] == "no-store"
        assert [(m[0], m[2]) for m in k.mails] == [("view@abc.example", "password")] and len(k.links.rows) == 1

    def test_a_double_send_with_the_same_key_makes_one_link(self):
        """@tc TC-LGN01-011-P02"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        first, second = k.approve(request.id, boss), k.approve(request.id, boss)
        assert first.status_code == second.status_code == 200 and len(k.mails) == 1 and len(k.links.rows) == 1

    def test_another_key_after_approval_is_409(self):
        """@tc TC-LGN01-011-P03"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        k.approve(request.id, boss, key="key-aaaaaaaa")
        r = k.approve(request.id, boss, key="key-bbbbbbbb")
        body = r.json()
        assert r.status_code == 409 and "ALREADY_DECIDED" in str(body)

    def test_an_administrator_of_another_tenant_is_403_and_logged(self):
        """@tc TC-LGN01-011-S01"""
        k, _, viewer = trio()
        stranger = k.person("x@other.example", ADMIN, OTHER)
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        assert k.approve(request.id, stranger).status_code == 403
        assert ("refused", viewer.id) in k.audit.events and not k.mails and k.open_request(viewer)

    def test_support_and_viewer_are_403(self):
        """@tc TC-LGN01-011-S02"""
        k, _, viewer = trio()
        support = k.person("s@x.example", 10002)
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        assert k.approve(request.id, support).status_code == 403 and k.approve(request.id, viewer, key="key-other-123").status_code == 403

    def test_no_session_is_401_a_missing_key_is_400_a_bad_id_is_400_unknown_is_404(self):
        """@tc TC-LGN01-011-E01"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        assert k.approve(request.id, None).status_code == 401
        assert k.approve(request.id, boss, key=None).status_code == 400
        assert k.approve(request.id, boss, key="short").status_code == 400
        assert k.approve("not-an-id", boss).status_code == 400
        assert k.approve(uuid.uuid4(), boss).status_code == 404

    def test_mail_down_is_503_and_the_request_stays_open(self):
        """@tc TC-LGN01-011-E04"""
        k = ResetKit(mail_ok=False)
        boss, viewer = k.person("boss@abc.example", ADMIN, TENANT), k.person("view@abc.example", VIEWER, TENANT)
        k.ask("view@abc.example")
        request = k.open_request(viewer)
        r = k.approve(request.id, boss)
        assert r.status_code == 503 and "abc.example" not in r.text and request.state == "pending"


class TestListRoute:
    def test_the_approver_sees_their_open_requests_and_the_answer_is_not_cached(self):
        """@tc TC-LGN01-011-J02"""
        k, boss, viewer = trio()
        k.ask("view@abc.example", "both")
        r = k.listing(boss)
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        items = r.json()["items"]
        assert [(i["username"], i["kind"], i["role"]) for i in items] == [("view@abc.example", "both", "tenant_viewer")] and items[0]["id"] == str(k.open_request(viewer).id)

    def test_after_approval_the_request_leaves_the_list(self):
        """@tc TC-LGN01-011-J03"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        k.approve(k.open_request(viewer).id, boss)
        assert k.listing(boss).json() == {"items": []}

    def test_no_session_is_401_and_a_person_who_may_approve_none_gets_an_empty_list(self):
        """@tc TC-LGN01-011-S02"""
        k, boss, viewer = trio()
        k.ask("view@abc.example")
        assert k.listing(None).status_code == 401 and k.listing(viewer).json() == {"items": []}
        stranger = k.person("x@other.example", ADMIN, OTHER)
        assert k.listing(stranger).json() == {"items": []}


class TestUnlockRoute:
    def test_the_named_approver_unlocks_a_locked_person_and_it_is_audited_once(self):
        """@tc TC-LGN01-003-J05"""
        k, boss, viewer = trio()
        viewer.failed_count, viewer.locked_at = 5, k.clock.now_utc()
        k.ask("view@abc.example")
        rid = k.open_request(viewer).id
        r = k.unlock(rid, boss)
        assert r.status_code == 200 and r.json() == {"unlocked": True} and r.headers["cache-control"] == "no-store"
        assert viewer.locked_at is None and viewer.failed_count == 0 and k.audit.events.count(("unlocked", viewer.id)) == 1
        assert k.unlock(rid, boss).status_code == 200 and k.audit.events.count(("unlocked", viewer.id)) == 1

    def test_the_unlock_does_not_approve_the_reset_or_send_anything(self):
        """@tc TC-LGN01-003-J06"""
        k, boss, viewer = trio()
        viewer.locked_at = k.clock.now_utc()
        k.ask("view@abc.example")
        k.unlock(k.open_request(viewer).id, boss)
        assert k.open_request(viewer).state == "pending" and not k.mails

    def test_someone_who_is_not_the_named_approver_is_403_and_the_person_stays_locked(self):
        """@tc TC-LGN01-003-S02"""
        k, boss, viewer = trio()
        stranger = k.person("other@xyz.example", ADMIN, OTHER)
        support = k.person("help@abc.example", 10002)
        viewer.locked_at = k.clock.now_utc()
        k.ask("view@abc.example")
        rid = k.open_request(viewer).id
        for who in (stranger, support, viewer):
            assert k.unlock(rid, who).status_code == 403
        assert viewer.locked_at is not None and ("unlocked", viewer.id) not in k.audit.events and k.audit.events.count(("refused", viewer.id)) == 3

    def test_no_session_is_401_and_an_unknown_request_is_404(self):
        """@tc TC-LGN01-003-E04"""
        k, boss, viewer = trio()
        assert k.unlock(uuid.uuid4()).status_code == 401
        assert k.unlock(uuid.uuid4(), boss).status_code == 404
