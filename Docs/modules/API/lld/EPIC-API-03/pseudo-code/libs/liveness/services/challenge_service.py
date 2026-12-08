"""
@file     libs/liveness/services/challenge_service.py
@module   Audit and logging
@description
  Integrator developer asks for a single-use challenge before a capture.
  In plain words: Integrator developer asks for a single-use challenge before a capture. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/challenge_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-006
@subtask  ST-API03-006-BE-04
@contract C-API03-02
"""

class ChallengeService:
    """
    @class ChallengeService
    @story US-API03-006
    @subtask ST-API03-006-BE-04
    @contract C-API03-02
    @owasp A01 AC-SEC-API-03-14
    In plain words: Integrator developer asks for a single-use challenge before a capture.
    @dependencies none
    Class RTM: US-API03-006 | ST-API03-006-BE-04 | C-API03-02 | A01 AC-SEC-API-03-14
    """

    def issue(self):
        """
        @method ChallengeService.issue
        @story US-API03-006
        """
        # TODO: A challenge works only for the tenant that asked for it
        raise NotImplementedError

    def consume(self):
        """
        @method ChallengeService.consume
        @story US-API03-006
        """
        # TODO: A challenge works only for the tenant that asked for it
        raise NotImplementedError

    def _flash_sequence(self):
        """
        @method ChallengeService._flash_sequence
        @story US-API03-006
        """
        # TODO: A challenge works only for the tenant that asked for it
        raise NotImplementedError

