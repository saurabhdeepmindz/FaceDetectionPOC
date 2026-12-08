"""
@file     apps/control_panel/test_main.py
@module   Access control
@description
  Tests of the control panel command registry.
  In plain words: the three commands are registered once, by name.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-014
@subtask  ST-LGN01-014-BE-02
@contract -
"""
import pytest

from apps.control_panel.commands.create_super_admin_command import CreateSuperAdminCommand
from apps.control_panel.main import register_commands


class TestRegisterCommands:
    def test_the_three_host_commands_are_registered(self):
        """@tc TC-LGN01-014-P01"""
        reg = register_commands()
        assert set(reg) == {"create-super-admin", "unlock-account", "verify-audit-chain"} and reg["create-super-admin"] is CreateSuperAdminCommand

    def test_an_existing_registry_is_extended(self):
        """@tc TC-LGN01-014-P01"""
        mine = {"other": object}
        assert register_commands(mine) is mine and "other" in mine and "create-super-admin" in mine

    def test_a_name_is_never_replaced(self):
        """@tc TC-LGN01-014-S01"""
        with pytest.raises(ValueError):
            register_commands({"create-super-admin": object})
