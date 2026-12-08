"""
@file     apps/control_panel/main.py
@module   Access control
@description
  Entry points of the host-side control panel: the command registry (create-super-admin, unlock-account, verify-audit-chain).
  In plain words: `register_commands` names the commands that can be run from the host; the web part (`create_app`) is not built yet.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-014
@subtask  ST-LGN01-014-BE-02
"""
from apps.control_panel.commands.create_super_admin_command import CreateSuperAdminCommand
from apps.control_panel.commands.unlock_account_command import UnlockAccountCommand
from apps.control_panel.commands.verify_audit_chain_command import VerifyAuditChainCommand


def register_commands(registry: dict | None = None) -> dict:
    """
    @method main.register_commands
    @story US-LGN01-014
    Adds the host commands to `registry` (a new one when none is given) and returns it; a name is never replaced.
    """
    target = {} if registry is None else registry
    for name, command in (("create-super-admin", CreateSuperAdminCommand), ("unlock-account", UnlockAccountCommand),
                          ("verify-audit-chain", VerifyAuditChainCommand)):
        if name in target:
            raise ValueError(f"command {name} is already registered")
        target[name] = command
    return target


def create_app():
    """The web part of the control panel; not built yet."""
    raise NotImplementedError
