"""
@file     libs/tenants/ports/test_first_admin_port.py
@module   Tenant administration
@description
  Tests of FirstAdminPort.
  In plain words: it is a contract only.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-06
"""
import pytest

from libs.tenants.ports.first_admin_port import FirstAdminPort


class TestFirstAdminPort:
    def test_it_is_abstract(self):
        """@tc TC-PLT01-002-J03"""
        with pytest.raises(TypeError):
            FirstAdminPort()

    def test_it_names_the_five_calls(self):
        """@tc TC-PLT01-002-P03"""
        assert FirstAdminPort.__abstractmethods__ == {"create_first_admin", "issue_invitation", "cancel_open_invitations", "find_first_admin", "invitation_state"}
