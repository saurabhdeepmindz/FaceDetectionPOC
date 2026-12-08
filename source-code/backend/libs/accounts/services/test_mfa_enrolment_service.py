"""
@file     libs/accounts/services/test_mfa_enrolment_service.py
@module   Session and credentials
@description
  Unit tests of the app registration.
  In plain words: stage rules, held secret, wrong code counting, locked account, step use.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/test_mfa_enrolment_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-03
@contract C-LGN01-09
@owasp   A07 AC-SEC-LGN-01-05
"""
import asyncio

import pytest

from libs.accounts import InvalidCodeException, LinkInvalidException
from libs.accounts.services.mfa_service import totp_step
from tests.api.credential_kit import CredentialKit


def _enrol(kit):
    return kit.enrolment


class TestMfaEnrolmentService:
    """
    @class TestMfaEnrolmentService
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-03
    @owasp A07 AC-SEC-LGN-01-05
    In plain words: the unit tests of the app registration.
    """

    def test_setup_needs_the_app_stage(self):
        """@tc TC-LGN01-009-J01"""
        kit = CredentialKit()
        service = _enrol(kit)
        kit.check(kit.link("invitation"))
        with pytest.raises(LinkInvalidException):
            asyncio.run(service.start_setup(kit.cookie))
        kit.set_password()
        assert asyncio.run(service.start_setup(kit.cookie))["otpauth_uri"].startswith("otpauth://totp/FaceDetectAPI:asha%40example.test")

    def test_an_app_reset_link_goes_straight_to_setup(self):
        """@tc TC-LGN01-009-J01"""
        kit = CredentialKit()
        kit.check(kit.link("mfa_reset"))
        assert "secret" in asyncio.run(_enrol(kit).start_setup(kit.cookie))

    def test_asking_again_replaces_the_held_secret(self):
        """@tc TC-LGN01-009-S01"""
        kit = CredentialKit()
        first = kit.ready_for_app()
        second = kit.mfa_setup().json()["secret"]
        assert first != second and kit.flow.pending_secret(kit.cookie) == second

    def test_each_wrong_code_counts_and_a_locked_account_is_refused_even_with_the_right_code(self):
        """@tc TC-LGN01-009-P01"""
        kit = CredentialKit()
        secret = kit.ready_for_app()
        for _ in range(5):
            with pytest.raises(InvalidCodeException):
                asyncio.run(_enrol(kit).register(kit.cookie, "000000" if kit.code_for(secret) != "000000" else "111111"))
        assert kit.user.status == "locked"
        with pytest.raises(InvalidCodeException):
            asyncio.run(_enrol(kit).register(kit.cookie, kit.code_for(secret)))
        assert not kit.sessions.rows

    def test_the_time_step_of_the_first_code_is_used_up(self):
        """@tc TC-LGN01-009-S01"""
        kit = CredentialKit()
        secret = kit.ready_for_app()
        code = kit.code_for(secret)
        kit.register(code)
        assert kit.factors.rows[kit.user.id].last_used_step == int(kit.clock.now_utc().timestamp()) // 30

    def test_totp_step_checks_form_and_window(self):
        """@tc TC-LGN01-009-J01"""
        kit = CredentialKit()
        seed = "JBSWY3DPEHPK3PXP"
        now = kit.clock.now_utc()
        assert totp_step(seed, kit.code_for(seed, -1), now) is not None
        assert totp_step(seed, kit.code_for(seed, 3), now) is None
        for bad in (None, 123456, "12345", "abcdef"):
            assert totp_step(seed, bad, now) is None

    def test_an_app_reset_link_is_used_up_by_the_registration(self):
        """@tc TC-LGN01-009-S02"""
        kit = CredentialKit()
        token = kit.link("mfa_reset")
        kit.check(token)
        secret = kit.mfa_setup().json()["secret"]
        assert all(row.used_at is None for row in kit.links.rows.values())
        assert kit.register(kit.code_for(secret)).status_code == 200
        assert all(row.used_at is not None for row in kit.links.rows.values())
        assert kit.check(token).status_code == 410

    def test_a_combined_reset_link_is_used_up_by_the_registration_not_before(self):
        """@tc TC-LGN01-009-S02"""
        kit = CredentialKit()
        token = kit.link("both")
        kit.check(token)
        assert kit.set_password().status_code == 200
        assert all(row.used_at is None for row in kit.links.rows.values())  # a failed app step can still be retried from the same flow
        secret = kit.mfa_setup().json()["secret"]
        assert kit.register(kit.code_for(secret)).status_code == 200
        assert all(row.used_at is not None for row in kit.links.rows.values())
        assert kit.check(token).status_code == 410

    def test_an_invitation_link_stays_as_it_was(self):
        """@tc TC-LGN01-009-S02"""
        kit = CredentialKit()
        kit.check(kit.link("invitation"))
        kit.set_password()
        secret = kit.mfa_setup().json()["secret"]
        assert kit.register(kit.code_for(secret)).status_code == 200
        assert all(row.used_at is not None for row in kit.links.rows.values())
