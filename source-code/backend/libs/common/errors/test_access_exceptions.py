"""
@file     libs/access/errors/test_access_exceptions.py
@module   Access control
@description
  unit tests of UnauthorizedException and ForbiddenException.
  In plain words: unit tests of UnauthorizedException and ForbiddenException.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/errors/test_access_exceptions.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-06
@contract C-SEC01-01
"""

import pytest

from libs.common.errors.forbidden_exception import ForbiddenException
from libs.common.errors.unauthorized_exception import UnauthorizedException


class TestAccessExceptions:
    """
    @class TestAccessExceptions
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-06
    In plain words: the tests of the two refusal exceptions and their standard codes.
    """

    def test_unauthorized_carries_code_and_status(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a missing or wrong credential is UNAUTHORIZED with status 401.
        """
        exc = UnauthorizedException()
        assert (exc.code, exc.http_status) == ("UNAUTHORIZED", 401)

    def test_forbidden_carries_code_and_status(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: a known caller without the right is FORBIDDEN with status 403.
        """
        exc = ForbiddenException()
        assert (exc.code, exc.http_status) == ("FORBIDDEN", 403)

    @pytest.mark.parametrize("cls", [UnauthorizedException, ForbiddenException])
    def test_message_is_fixed_and_holds_no_detail(self, cls):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the text never names the reason (wrong key, unknown user), so nothing leaks.
        """
        assert cls().message == cls("a secret reason").message
        assert "secret" not in str(cls("a secret reason"))

    @pytest.mark.parametrize("cls", [UnauthorizedException, ForbiddenException])
    def test_can_be_raised_and_caught_as_exception(self, cls):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: both are real exceptions, so a failed check ends the request in a refusal.
        """
        with pytest.raises(cls):
            raise cls()
