"""
@file     libs/queues/ports/job_queue_port.py
@module   Input handling
@description
  (JSON only, schema from a fixed registry, ).
  In plain words: (JSON only, schema from a fixed registry, ). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/queues/ports/job_queue_port.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-01
"""

class JobQueuePort:
    """
    @class JobQueuePort
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-01
    In plain words: (JSON only, schema from a fixed registry, ).
    @dependencies none
    Class RTM: US-SEC01-012 | ST-SEC01-012-BE-01 | no contract
    """

    def enqueue(self, name, payload):
        """
        @method JobQueuePort.enqueue
        @story US-SEC01-012
        """
        # TODO: steps of JobQueuePort.enqueue as the LLD slice describes them
        raise NotImplementedError

    def dequeue(self):
        """
        @method JobQueuePort.dequeue
        @story US-SEC01-012
        """
        # TODO: steps of JobQueuePort.dequeue as the LLD slice describes them
        raise NotImplementedError

    def register(self, name, schema):
        """
        @method JobQueuePort.register
        @story US-SEC01-012
        """
        # TODO: steps of JobQueuePort.register as the LLD slice describes them
        raise NotImplementedError

    def parse(self, name, raw_json):
        """
        @method JobQueuePort.parse
        @story US-SEC01-012
        """
        # TODO: steps of JobQueuePort.parse as the LLD slice describes them
        raise NotImplementedError

