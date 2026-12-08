"""
@file     scripts/gate_locked_install.py
@module   Configuration and delivery
@description
  install only from the lock file with hashes from the approved registry; a mismatch stops the build.
  In plain words: install only from the lock file with hashes from the approved registry; a mismatch stops the build. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_locked_install.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-01
"""

class LockedInstallGate:
    """
    @class LockedInstallGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-01
    @owasp A06 AC-SEC-PLT-34
    In plain words: install only from the lock file with hashes from the approved registry; a mismatch stops the build.
    @dependencies uv.lock
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-01 | no contract | A06 AC-SEC-PLT-34
    """

    def run(self):
        """
        @method LockedInstallGate.run
        @story US-SEC01-024
        """
        # TODO: step 1: `uv sync --frozen` and `npm ci`; the lock sources must be the approved registry; a hash mismatch stops the build (uses `uv.lock`, lock file of the console)
        raise NotImplementedError

