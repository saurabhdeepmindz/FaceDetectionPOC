"""
@file     tests/api/test_set_password_api.py
@module   Session and credentials
@description
  API tests of the set-password step.
  In plain words: after the link check: a first password, a reset, the rules, the replies that are never stored.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_set_password_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-11
@contract C-LGN01-07
@owasp   A02 AC-SEC-LGN-01-14
"""
import logging

from tests.api.credential_kit import HASHER, NEW, OLD, CredentialKit


class TestSetPasswordApi:
    """
    @class TestSetPasswordApi
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-11
    In plain words: the set-password step through the real routes with in-memory storage.
    """

    def test_invitation_sets_the_password_and_the_next_step_is_the_app(self):
        """@tc TC-LGN01-008-J01"""
        k = CredentialKit()
        assert k.check(k.link("invitation")).status_code == 200
        r = k.set_password()
        assert r.status_code == 200 and r.json() == {"next_step": "set_up_app"}
        assert HASHER.verify(NEW, k.users.rows[k.user.id].password_hash)
        assert k.audit.events == [("password_set", k.user.id)]
        assert k.link("invitation") and k.check(k.link("invitation")).status_code == 200  # a fresh link still works (the earlier one is used)

    def test_both_fields_must_match_and_a_missing_flow_is_refused(self):
        """@tc TC-LGN01-008-P01"""
        k = CredentialKit()
        k.check(k.link("invitation"))
        r = k.set_password(NEW, NEW + "x")
        assert r.status_code == 400 and r.json()["error"]["code"] == "INVALID_REQUEST"
        assert k.post("/password/set", {"new_password": NEW, "repeat_password": NEW}, cookie=None).status_code == 410
        assert k.post("/password/set", {"new_password": NEW, "repeat_password": NEW}, cookie="Z" * 43).status_code == 410
        assert HASHER.verify(OLD, k.users.rows[k.user.id].password_hash)

    def test_reset_ends_old_password(self):
        """@tc TC-LGN01-008-J02"""
        k = CredentialKit()
        k.check(k.link("reset"))
        r = k.set_password()
        assert r.status_code == 200 and r.json() == {"next_step": "sign_in"}
        stored = k.users.rows[k.user.id].password_hash
        assert HASHER.verify(NEW, stored) and not HASHER.verify(OLD, stored)
        assert k.flow.read(k.cookie) is None
        assert k.set_password("another-Phrase-55-garden").status_code == 410  # the flow and the link are used up

    def test_a_broken_rule_is_422_names_the_rule_and_keeps_old_password_and_link(self):
        """@tc TC-LGN01-008-S01"""
        k = CredentialKit()
        k.check(k.link("reset"))
        for bad, rule in (("short1", "min_length_12"), ("onlyletterslong", "needs_letter_and_digit"), ("password1234", "common_password"), (OLD, "not_one_of_last_5")):
            r = k.set_password(bad)
            assert r.status_code == 422 and r.json()["error"]["code"] == "PASSWORD_REJECTED"
            assert r.json()["error"]["fields"] == [{"field": "new_password", "rule": rule}], bad
        assert HASHER.verify(OLD, k.users.rows[k.user.id].password_hash)
        assert k.set_password().status_code == 200  # the same link and flow still work

    def test_the_reply_is_not_stored_and_holds_no_value(self, caplog):
        """@tc TC-LGN01-008-S02"""
        k = CredentialKit()
        token = k.link("invitation")
        k.check(token)
        with caplog.at_level(logging.DEBUG):
            r = k.set_password()
            bad = k.set_password("short1")
        assert r.headers["cache-control"] == "no-store" and r.headers["pragma"] == "no-cache"
        for reply in (r, bad):
            assert all(v not in reply.text for v in (NEW, "short1", token, k.cookie))
        assert all(v not in caplog.text for v in (NEW, "short1", token, k.cookie))
        assert all(NEW not in str(e) for e in k.audit.events)

    def test_bad_length_400(self):
        """@tc TC-LGN01-008-S03"""
        k = CredentialKit()
        k.check(k.link("reset"))
        for body in ({"new_password": "p" * 1025, "repeat_password": "p" * 1025}, {"new_password": 5, "repeat_password": 5}, {"new_password": "", "repeat_password": ""}, {}):
            r = k.post("/password/set", body)
            assert r.status_code == 400 and r.json()["error"]["code"] == "INVALID_REQUEST"
        assert HASHER.verify(OLD, k.users.rows[k.user.id].password_hash)

    def test_a_second_factor_link_cannot_set_a_password(self):
        """@tc TC-LGN01-008-S01"""
        k = CredentialKit()
        k.check(k.link("mfa_reset"))
        assert k.set_password().status_code == 410
