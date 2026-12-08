"""
@file     libs/employees/errors/photo_rejected_exception.py
@module   Platform security
@description
  422.
  In plain words: 422. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/employees/errors/photo_rejected_exception.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-07
@contract C-TEN03-01
"""

class PhotoRejectedException:
    """
    @class PhotoRejectedException
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-07
    @contract C-TEN03-01
    @owasp A02 AC-SEC-TEN-10-09
    In plain words: 422.
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-07 | C-TEN03-01 | A02 AC-SEC-TEN-10-09
    """

    def to_body(self):
        """
        @method PhotoRejectedException.to_body
        @story US-TEN03-001
        """
        # TODO: Error bodies for a refused photo carry the reason code and hint only, never the picture
        raise NotImplementedError

