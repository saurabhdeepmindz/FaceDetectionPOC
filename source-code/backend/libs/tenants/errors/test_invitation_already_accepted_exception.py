"""
@file     libs/tenants/errors/test_invitation_already_accepted_exception.py
@module   Tenant administration
@description
  Tests of InvitationAlreadyAcceptedException.
  In plain words: code and status.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-003
@subtask  ST-PLT01-003-BE-03
"""
from libs.common import BaseApiException
from libs.tenants.errors.invitation_already_accepted_exception import InvitationAlreadyAcceptedException


class TestInvitationAlreadyAcceptedException:
    def test_code_and_status(self):
        """@tc TC-PLT01-003-J01"""
        e = InvitationAlreadyAcceptedException()
        assert isinstance(e, BaseApiException) and (e.code, e.http_status) == ("ALREADY_ACCEPTED", 409)

    def test_the_text_names_no_account(self):
        """@tc TC-PLT01-003-P01"""
        e = InvitationAlreadyAcceptedException()
        assert str(e) == "ALREADY_ACCEPTED" and "@" not in e.message
