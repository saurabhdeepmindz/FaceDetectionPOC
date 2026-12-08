"""
@file     apps/recognition_api/presenters/identify_response_presenter.py
@module   Input handling
@description
  Integrator developer identifies a person in one group.
  In plain words: Integrator developer identifies a person in one group. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/presenters/identify_response_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-003
@subtask  ST-API02-003-BE-03
@contract C-API02-02
"""

class IdentifyResponsePresenter:
    """
    @class IdentifyResponsePresenter
    @story US-API02-003
    @subtask ST-API02-003-BE-03
    @contract C-API02-02
    @owasp A01 AC-SEC-API-02-15
    @owasp A01 AC-SEC-API-02-18
    @owasp A02 AC-SEC-API-02-15
    @owasp A02 AC-SEC-API-02-18
    In plain words: Integrator developer identifies a person in one group.
    @dependencies none
    Class RTM: US-API02-003 | ST-API02-003-BE-03 | C-API02-02 | A01 AC-SEC-API-02-15; A01 AC-SEC-API-02-18; A02 AC-SEC-API-02-15; A02 AC-SEC-API-02-18
    """

    def present(self):
        """
        @method IdentifyResponsePresenter.present
        @story US-API02-003
        """
        # TODO: The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0
        raise NotImplementedError

    def visible_candidates(self):
        """
        @method IdentifyResponsePresenter.visible_candidates
        @story US-API02-003
        """
        # TODO: The reply names only employees of the caller's tenant and group; no template or vector; similarity clamped 0.0 to 1.0
        raise NotImplementedError

