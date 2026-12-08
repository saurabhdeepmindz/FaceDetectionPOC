"""
@file     libs/queues/ports/bulk_photo_hold_fakes.py
@module   Error handling
@description
  purge. Stand-in: process inside the upload request; nothing is held.
  In plain words: purge. Stand-in: process inside the upload request; nothing is held. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/queues/ports/bulk_photo_hold_fakes.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-006
@subtask  ST-API07-006-BE-03
"""

class InMemoryBulkPhotoHold:
    """
    @class InMemoryBulkPhotoHold
    @story US-API07-006
    @subtask ST-API07-006-BE-03
    In plain words: purge. Stand-in: process inside the upload request; nothing is held.
    @dependencies none
    Class RTM: US-API07-006 | ST-API07-006-BE-03 | no contract
    """

    def hold(self):
        """
        @method InMemoryBulkPhotoHold.hold
        @story US-API07-006
        """
        # TODO: steps of InMemoryBulkPhotoHold.hold as the LLD slice describes them
        raise NotImplementedError

    def take(self):
        """
        @method InMemoryBulkPhotoHold.take
        @story US-API07-006
        """
        # TODO: steps of InMemoryBulkPhotoHold.take as the LLD slice describes them
        raise NotImplementedError

