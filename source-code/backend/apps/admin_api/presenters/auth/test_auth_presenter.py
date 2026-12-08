"""
@file     apps/admin_api/presenters/auth/test_auth_presenter.py
@module   Access control
@description  Tests of AuthPresenter.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-03
"""
from apps.admin_api.presenters.auth.auth_presenter import AuthPresenter


class TestAuthPresenter:
    def test_step_one_shows_only_mfa_required(self):
        """@tc TC-LGN01-001-P01"""
        assert AuthPresenter().present_step_one() == {"mfa_required": True}

    def test_failure_has_one_shape_for_every_cause(self):
        """@tc TC-LGN01-001-S01"""
        p = AuthPresenter()
        assert p.present_failure() == p.present_failure(None) and p.present_failure()["code"] == "INVALID_CREDENTIALS"

    def test_attempts_left_only_when_a_real_number_is_given(self):
        """@tc TC-LGN01-001-J01"""
        p = AuthPresenter()
        assert p.present_failure(3)["attempts_left"] == 3 and p.present_failure(0)["attempts_left"] == 0
        assert "attempts_left" not in p.present_failure(True) and "attempts_left" not in p.present_failure(-1)

    def test_failure_text_names_neither_field_nor_lock(self):
        """@tc TC-LGN01-001-S01"""
        text = str(AuthPresenter().present_failure(2)).lower()
        assert "locked" not in text and "unknown" not in text
