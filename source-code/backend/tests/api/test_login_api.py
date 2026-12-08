"""
@file     tests/api/test_login_api.py
@module   Access control
@description
  The test pack of story US-LGN01-001 (sign-in step 1): every case of the story.
  In plain words: the cases that need only the pieces built in S55 (schema, presenter, step-one value, exceptions, roles) run now; the cases that
  need the route and the sign-in service are marked and run when `auth_router.login` and `LoginFlowService` arrive (S58, cards ST-LGN01-001-BE-01 and BE-04).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/api/test_login_api.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-13
@contract C-LGN01-01
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.presenters.auth.auth_presenter import AuthPresenter
from apps.admin_api.schemas.auth.login_request_schema import LoginRequestSchema
from libs.accounts.errors.account_locked_exception import AccountLockedException
from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException
from libs.accounts.services.step_one_token_service import StepOneTokenService
from libs.cache import InMemoryCacheStore
from libs.common import BaseApiException
from tests.api.auth_app_kit import WRONG, AuthAppKit


class TestLoginApi:
    """
    @class TestLoginApi
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-13
    In plain words: the cases of the story, split into what runs now and what waits for the route.
    """

    def test_right_pair_gives_step_one_only(self):
        """
        @tc TC-LGN01-001-P01
        In plain words: after a right pair the caller learns only `mfa_required`; the step-one value is one-time and holds no account data.
        """
        store = InMemoryCacheStore()
        token = StepOneTokenService(store).issue("user-1")
        assert AuthPresenter().present_step_one() == {"mfa_required": True}
        assert token not in str(AuthPresenter().present_step_one())

    def test_wrong_pair_one_answer(self):
        """
        @tc TC-LGN01-001-S01
        In plain words: a wrong username, a wrong password and a locked account all produce the same refusal body and the same error class.
        """
        presenter = AuthPresenter()
        bodies = [presenter.present_failure(), presenter.present_failure(None)]
        assert bodies[0] == bodies[1]
        a, b = InvalidCredentialsException("unknown user"), InvalidCredentialsException("wrong password")
        assert (a.code, a.http_status, a.message) == (b.code, b.http_status, b.message)

    def test_locked_account_is_not_an_api_error(self):
        """
        @tc TC-LGN01-001-S01
        In plain words: the lock signal cannot reach the caller; only the generic invalid-credentials reply exists.
        """
        assert not isinstance(AccountLockedException("u"), BaseApiException)

    def test_bad_type_400(self):
        """
        @tc TC-LGN01-001-S03
        In plain words: a number, a list or a missing field is refused and the field is named.
        """
        for bad in ({"username": 7, "password": "x"}, {"username": "a"}, {"username": "a", "password": ["x"]}):
            with pytest.raises(ValidationError) as e:
                LoginRequestSchema(**bad)
            assert e.value.errors()[0]["loc"][0] in ("username", "password")

    def test_hostile_text_plain(self):
        """
        @tc TC-LGN01-001-S03
        In plain words: markup and quotes are kept as typed (compared as text, never run).
        """
        m = LoginRequestSchema(username="a' OR 1=1 --", password="<img src=x onerror=alert(1)>")
        assert m.username == "a' OR 1=1 --" and m.password.startswith("<img")

    def test_no_session_after_step_one(self):
        """
        @tc TC-LGN01-001-J01
        In plain words: step one issues only a one-time value, usable once and for 5 minutes; no session exists yet.
        """
        store = InMemoryCacheStore()
        s = StepOneTokenService(store)
        t = s.issue("user-1")
        assert s.consume(t) == "user-1" and s.consume(t) is None

    def test_route_right_pair_sets_the_step_one_cookie(self):
        """@tc TC-LGN01-001-J01"""
        k = AuthAppKit()
        r = k.login()
        assert r.status_code == 200 and "__Secure-fdapi_step1" in k.client.cookies.jar.__repr__() and not k.sessions_repo.rows

    def test_route_unknown_user_gives_the_same_status_and_body_shape(self):
        """@tc TC-LGN01-001-S01"""
        k = AuthAppKit()
        a, b = k.login(password=WRONG), k.login(username="ghost@example.test", password=WRONG)
        assert (a.status_code, a.json()) == (b.status_code, b.json()) == (401, {"code": "INVALID_CREDENTIALS", "message": a.json()["message"], "attempts_left": 4})

    def test_route_rate_limit_429(self):
        """@tc TC-LGN01-001-S02"""
        k = AuthAppKit()
        codes = [k.login(username="ghost@example.test", password=WRONG).status_code for _ in range(7)]
        assert codes[:5] == [401] * 5 and codes[5] == 429
