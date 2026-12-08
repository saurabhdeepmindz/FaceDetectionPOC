"""
@file     apps/recognition_api/presenters/error_presenter.py
@module   Error handling
@description
  returns the JSON response; registered in.
  In plain words: returns the JSON response; registered in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/presenters/error_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-04
@contract C-SEC01-01
"""

class ErrorPresenter:
    """
    @class ErrorPresenter
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-04
    @contract C-SEC01-01
    In plain words: returns the JSON response; registered in.
    @dependencies ErrorBodyService.build
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-04 | C-SEC01-01
    """

    def present(self, request, exc):
        """
        @method ErrorPresenter.present
        @story US-SEC01-026
        """
        # TODO: step 1: Registered for `BaseApiException`, request validation and `Exception` in `create_app` (uses `ErrorBodyService.build`)
        raise NotImplementedError

