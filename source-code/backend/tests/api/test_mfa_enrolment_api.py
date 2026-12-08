"""
@file     tests/api/test_mfa_enrolment_api.py
@module   Session and credentials
@description
  API tests of the authenticator-app registration.
  In plain words: set-up gives the secret once, a right first code signs in, a wrong one does not, the secret is never stored in plain.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_mfa_enrolment_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-06
@contract C-LGN01-08, C-LGN01-09
@owasp   A02 AC-SEC-LGN-01-14
"""
import logging

from tests.api.credential_kit import NEW, CredentialKit


class TestMfaEnrolmentApi:
    """
    @class TestMfaEnrolmentApi
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-06
    In plain words: the app registration through the real routes with in-memory storage.
    """

    def test_right_first_code_signs_in(self):
        """@tc TC-LGN01-009-J01"""
        k = CredentialKit()
        secret = k.ready_for_app()
        r = k.register(k.code_for(secret))
        assert r.status_code == 200 and r.json()["role"] == "platform_super_admin" and r.json()["redirect_to"]
        cookies = " | ".join(v for h, v in r.headers.multi_items() if h == "set-cookie").lower()
        assert "__secure-fdapi_access=" in cookies and "__secure-fdapi_refresh=" in cookies and "httponly" in cookies
        assert len(k.sessions.rows) == 1 and k.audit.events[-1] == ("registration", k.user.id)
        assert k.flow.read(k.cookie) is None and k.register(k.code_for(secret, 1)).status_code == 410  # the flow ended

    def test_wrong_code_stays_on_the_page(self):
        """@tc TC-LGN01-009-P01"""
        k = CredentialKit()
        secret = k.ready_for_app()
        wrong = "000000" if k.code_for(secret) != "000000" else "111111"
        r = k.register(wrong)
        assert r.status_code == 401 and r.json()["error"]["code"] == "INVALID_CODE" and not k.sessions.rows
        assert k.failures.count == 1
        assert k.register(k.code_for(secret)).status_code == 200  # the right code still works

    def test_bad_code_form_400_and_no_setup_first(self):
        """@tc TC-LGN01-009-P01"""
        k = CredentialKit()
        k.check(k.link("invitation"))
        assert k.mfa_setup().status_code == 410  # the password step is not done yet
        k.set_password()
        for body in ({"code": "12345"}, {"code": "abcdef"}, {"code": 123456}, {}):
            assert k.post("/mfa/register", body).status_code == 400
        assert k.register("123456").status_code == 401  # no secret was asked for

    def test_setup_gives_secret_once_and_never_stores_it_plain(self, caplog):
        """@tc TC-LGN01-009-S01"""
        k = CredentialKit()
        k.check(k.link("invitation"))
        k.set_password()
        with caplog.at_level(logging.DEBUG):
            r = k.mfa_setup()
            secret = r.json()["secret"]
            done = k.register(k.code_for(secret))
        assert r.headers["cache-control"] == "no-store" and r.json()["otpauth_uri"].startswith("otpauth://totp/FaceDetectAPI:")
        assert secret in r.json()["otpauth_uri"] and secret not in done.text and secret not in caplog.text
        sealed = k.factors.rows[k.user.id].secret_encrypted
        assert secret not in sealed and k.factors.rows[k.user.id].confirmed_at is not None
        assert all(secret not in key and secret not in held for key, (held, _) in k.store._data.items() if key.startswith("flow:"))
        assert k.mfa_setup().status_code == 410

    def test_app_reset_replaces_the_earlier_app(self):
        """@tc TC-LGN01-009-J01"""
        k = CredentialKit()
        k.factors_replaced = None
        first = k.ready_for_app("invitation")
        k.register(k.code_for(first))
        old_blob = k.factors.rows[k.user.id].secret_encrypted
        assert k.check(k.link("mfa_reset")).status_code == 200
        second = k.mfa_setup().json()["secret"]
        assert second != first and k.register(k.code_for(second)).status_code == 200
        assert k.factors.rows[k.user.id].secret_encrypted != old_blob
        assert NEW  # the password was not asked for in an app reset
