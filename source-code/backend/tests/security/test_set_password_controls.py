"""
@file     tests/security/test_set_password_controls.py
@module   Session and credentials
@description
  Security cases of the set-password and app registration steps.
  In plain words: the rules, the replies that are never stored and the secret shown once.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/security/test_set_password_controls.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-11
@contract C-LGN01-07, C-LGN01-08
@owasp   A02 AC-SEC-LGN-01-14
"""
from tests.api.credential_kit import HASHER, NEW, OLD, CredentialKit


class TestSetPasswordControls:
    """
    @class TestSetPasswordControls
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-11
    @owasp A02 AC-SEC-LGN-01-14
    In plain words: the security cases of the credential steps.
    """

    def test_ac_sec_lgn_01_06(self):
        """@tc TC-LGN01-008-S01"""
        k = CredentialKit()
        k.check(k.link("reset"))
        for bad in ("short1", "onlyletterslong", "123456789012", "password1234", OLD):
            r = k.set_password(bad)
            assert r.status_code == 422 and r.json()["error"]["fields"][0]["rule"]
        assert HASHER.verify(OLD, k.users.rows[k.user.id].password_hash)

    def test_ac_sec_lgn_01_14(self):
        """@tc TC-LGN01-008-S02"""
        k = CredentialKit()
        token = k.link("invitation")
        k.check(token)
        r = k.set_password()
        assert r.headers["cache-control"] == "no-store" and all(v not in r.text for v in (NEW, token, k.cookie))
        secret = k.mfa_setup()
        assert secret.headers["cache-control"] == "no-store"
        done = k.register(k.code_for(secret.json()["secret"]))
        assert secret.json()["secret"] not in done.text and done.headers["cache-control"] == "no-store"
        stored = k.users.rows[k.user.id].password_hash
        assert NEW not in stored and stored.startswith("$argon2")

    def test_ac_sec_lgn_01_13(self):
        """@tc TC-LGN01-008-S03"""
        k = CredentialKit()
        k.check(k.link("reset"))
        r = k.post("/password/set", {"new_password": "p" * 5000, "repeat_password": "p" * 5000})
        assert r.status_code == 400 and r.json()["error"]["fields"]
        assert HASHER.verify(OLD, k.users.rows[k.user.id].password_hash)

    def test_the_error_replies_are_not_stored_either(self):
        """@tc TC-LGN01-008-S02"""
        k = CredentialKit()
        k.check(k.link("reset"))
        for reply in (k.set_password("short1"), k.set_password(NEW, NEW + "x"), k.post("/password/set", {"new_password": "p" * 5000, "repeat_password": "p" * 5000}),
                      k.post("/password/set", {"new_password": NEW, "repeat_password": NEW}, cookie=None), k.register("000000")):
            assert reply.status_code >= 400 and reply.headers["cache-control"] == "no-store" and reply.headers["pragma"] == "no-cache"

