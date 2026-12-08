"""
@file     libs/common/errors/test_conflict_exception.py
@module   Error handling
@description
  Test of the conflict refusal.
  In plain words: checks the fixed code CONFLICT, status 409 and the fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-009, US-SEC01-010
@subtask  ST-SEC01-009-BE-04
@contract C-SEC01-01
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/errors/conflict_exception.py
"""
from libs.common.errors.base_exception import BaseApiException
from libs.common.errors.conflict_exception import ConflictException


class TestConflictException:
    """
    @class TestConflictException
    @story US-SEC01-009, US-SEC01-010
    @subtask ST-SEC01-009-BE-04
    In plain words: the tests of this piece; supporting test, no TC id.
    """

    def test_fixed_code_status_message(self):
        """
        @method TestConflictException.test_fixed_code_status_message
        @story US-SEC01-009
        """
        exc = ConflictException()
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("CONFLICT", 409)
        assert exc.message and "password" not in exc.message.lower()

    def test_text_is_the_code_only(self):
        """
        @method TestConflictException.test_text_is_the_code_only
        @story US-SEC01-010
        """
        assert str(ConflictException(hint="Use a new key.")) == "CONFLICT"
