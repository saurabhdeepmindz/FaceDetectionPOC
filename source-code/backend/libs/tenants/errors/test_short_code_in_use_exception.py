"""
@file     libs/tenants/errors/test_short_code_in_use_exception.py
@module   Tenant administration
@description
  Tests of ShortCodeInUseException.
  In plain words: code, status, and the name of the other tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-08
"""
from libs.common import BaseApiException
from libs.tenants.errors.short_code_in_use_exception import ShortCodeInUseException


class TestShortCodeInUseException:
    def test_code_and_status(self):
        """@tc TC-PLT01-002-J02"""
        e = ShortCodeInUseException("Alpha Industries")
        assert isinstance(e, BaseApiException) and e.code == "SHORT_CODE_IN_USE" and e.http_status == 409

    def test_it_names_the_other_tenant_in_the_hint_only(self):
        """@tc TC-PLT01-002-P02"""
        e = ShortCodeInUseException("Alpha Industries")
        assert e.hint == "Used by Alpha Industries." and "Alpha" not in str(e)
        assert ShortCodeInUseException().hint is None
