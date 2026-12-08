"""@file     libs/accounts/services/test_sign_in_service.py
@module   Session and credentials
@description
  SignInService.
  In plain words: SignInService. 
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/services/test_sign_in_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016, US-SEC01-014, US-SEC01-015
@subtask  ST-SEC01-016-BE-06
"""

import hashlib

import pytest

from libs.cache import RateLimitedException
from libs.common import ServiceUnavailableException, UnauthorizedException
from tests.security.helpers.sign_in_kit import ADDRESS, NAME, RIGHT_WORDS, add_user, build, code, enrol, run


def _refused(kit, name=NAME, password=RIGHT_WORDS, address=ADDRESS):
    with pytest.raises(UnauthorizedException) as caught:
        run(kit.service.sign_in(name, password, address))
    return caught.value


class TestSignInService:
    """
    @class TestSignInService
    @story US-SEC01-016, US-SEC01-014, US-SEC01-015
    @subtask ST-SEC01-016-BE-06
    In plain words: the unit tests of the sign-in flow.
    """

    def test_tc_sec01_016_s01(self):
        """
        @tc TC-SEC01-016-S01
        @story US-SEC01-016
        @ac AC-SEC01-016-01
        In plain words: an unknown name, a wrong password and a locked account get the very same refusal.
        """
        kit = build()
        add_user(kit)
        locked = add_user(kit, "locked@example.test")
        for _ in range(5):
            run(kit.lock.register_failure(locked))
        answers = {(e.http_status, e.code, e.message) for e in (
            _refused(kit, "nobody@example.test"), _refused(kit, NAME, "wrong-password-1"), _refused(kit, "locked@example.test"))}
        assert len(answers) == 1

    def test_a_right_password_signs_in_a_role_without_second_proof(self):
        kit = build()
        user = add_user(kit)
        made = run(kit.service.sign_in(f"  {NAME.upper()} ", RIGHT_WORDS, ADDRESS))
        assert made["outcome"] == "signed_in" and made["session"]["user_id"] == user.id
        assert kit.audit.entries[-1]["result"] == "success"

    def test_the_fifth_wrong_try_locks_and_then_even_the_right_password_is_refused(self):
        kit = build()
        user = add_user(kit)
        for i in range(5):
            _refused(kit, password=f"wrong-words-{i}", address=f"198.51.100.{i}")
        assert kit.lock.is_locked(user)
        _refused(kit, address="198.51.100.77")
        assert [e["action"] for e in kit.audit.entries].count("lock") == 1

    def test_a_good_sign_in_clears_earlier_wrong_tries(self):
        kit = build()
        user = add_user(kit)
        for i in range(4):
            _refused(kit, password=f"wrong-words-{i}", address=f"198.51.100.{i}")
        run(kit.service.sign_in(NAME, RIGHT_WORDS, "198.51.100.50"))
        assert user.failed_count == 0

    def test_the_audit_never_holds_the_typed_name_or_password(self):
        kit = build()
        _refused(kit, "typed.secret@example.test", "typed-password-xyz")
        text = repr(kit.audit.entries)
        assert "typed.secret" not in text and "typed-password-xyz" not in text
        assert kit.audit.entries[0]["details"]["name_hash"] == hashlib.sha256(b"typed.secret@example.test").hexdigest()[:32]

    @pytest.mark.parametrize("name", [None, 5, "", "   ", "x" * 300, b"asha", ["a"], "' OR 1=1 --", "a\x00b"])
    def test_an_odd_name_is_the_same_refusal(self, name):
        kit = build()
        add_user(kit)
        assert _refused(kit, name).message == _refused(kit, "nobody@example.test").message

    @pytest.mark.parametrize("password", [None, 5, b"x", "", "x" * 5000])
    def test_an_odd_password_is_the_same_refusal(self, password):
        kit = build()
        add_user(kit)
        _refused(kit, NAME, password)

    def test_the_sixth_try_for_a_name_and_address_is_429_and_a_broken_store_is_503(self):
        kit = build()
        add_user(kit)
        for _ in range(5):
            _refused(kit, password="wrong-words-one")
        with pytest.raises(RateLimitedException):
            run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))
        from libs.cache import InMemoryCacheStore

        class Broken(InMemoryCacheStore):
            def incr(self, name, ttl):
                raise ConnectionError("down")

        broken = build(Broken())
        add_user(broken)
        with pytest.raises(ServiceUnavailableException):
            run(broken.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))

    def test_a_hostile_address_text_does_not_become_a_bucket_name(self):
        kit = build()
        add_user(kit)
        for client in ("a b\r\nc", None, "x" * 500, "../x"):
            assert run(kit.service.sign_in(NAME, RIGHT_WORDS, client))["outcome"] == "signed_in"

    def test_a_role_that_needs_a_second_proof_gets_a_challenge_not_a_session(self):
        kit = build()
        user = add_user(kit, role="20001")
        made = run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))
        assert made["outcome"] == "mfa_required" and "session" not in made and not kit.sessions.rows
        assert kit.challenges.take(made["challenge_id"]) == str(user.id)

    def test_the_second_proof_finishes_the_sign_in_once(self):
        kit = build()
        user = add_user(kit, role="20001")
        secret = enrol(kit, user)
        challenge = run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))["challenge_id"]
        done = run(kit.service.complete_mfa(challenge, code(secret, kit.clock), ADDRESS))
        assert done["outcome"] == "signed_in" and done["session"]["user_id"] == user.id
        with pytest.raises(UnauthorizedException):  # the challenge is gone
            run(kit.service.complete_mfa(challenge, code(secret, kit.clock), ADDRESS))

    def test_a_wrong_code_uses_up_the_challenge_and_counts_toward_the_lock(self):
        kit = build()
        user = add_user(kit, role="20001")
        enrol(kit, user)
        challenge = run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))["challenge_id"]
        with pytest.raises(UnauthorizedException):
            run(kit.service.complete_mfa(challenge, "000000", ADDRESS))
        assert user.failed_count == 1
        with pytest.raises(UnauthorizedException):
            run(kit.service.complete_mfa(challenge, "000000", ADDRESS))

    @pytest.mark.parametrize("bad", [None, 5, "", "short", "x" * 300, "../../etc"])
    def test_an_unknown_or_odd_challenge_is_refused(self, bad):
        kit = build()
        with pytest.raises(UnauthorizedException):
            run(kit.service.complete_mfa(bad, "123456", ADDRESS))

    def test_a_locked_or_disabled_account_cannot_finish_the_second_proof(self):
        kit = build()
        user = add_user(kit, role="20001")
        secret = enrol(kit, user)
        challenge = run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))["challenge_id"]
        for _ in range(5):
            run(kit.lock.register_failure(user))
        with pytest.raises(UnauthorizedException):
            run(kit.service.complete_mfa(challenge, code(secret, kit.clock), ADDRESS))

    def test_sign_out_ends_the_session(self):
        kit = build()
        add_user(kit)
        made = run(kit.service.sign_in(NAME, RIGHT_WORDS, ADDRESS))["session"]
        run(kit.service.sign_out(made["session_id"]))
        with pytest.raises(UnauthorizedException):
            run(kit.session_service.validate(made["access"]))
