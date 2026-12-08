"""
@file     libs/audit/services/platform_audit_recorder.py
@module   Input handling
@description
  Super Administrator: every platform administrator action is recorded and can be read.
  In plain words: Super Administrator: every platform administrator action is recorded and can be read. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/libs/audit/services/platform_audit_recorder.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-02
@contract C-PLT04-07
"""

class PlatformAuditRecorder:
    """
    @class PlatformAuditRecorder
    @story US-PLT04-007
    @subtask ST-PLT04-007-BE-02
    @contract C-PLT04-07
    @owasp A09 AC-SEC-PLT-08-02
    @owasp A09 AC-SEC-PLT-08-10
    In plain words: Super Administrator: every platform administrator action is recorded and can be read.
    @dependencies none
    Class RTM: US-PLT04-007 | ST-PLT04-007-BE-02 | C-PLT04-07 | A09 AC-SEC-PLT-08-02; A09 AC-SEC-PLT-08-10
    """

    def record_action(self):
        """
        @method PlatformAuditRecorder.record_action
        @story US-PLT04-007
        """
        # TODO: Role change writes who, what, when, result
        raise NotImplementedError

