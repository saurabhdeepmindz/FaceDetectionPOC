"""
@file     apps/recognition_api/presenters/liveness_response_presenter.py
@module   Access control
@description
  Integrator developer asks only whether a real person is in front of the camera.
  In plain words: Integrator developer asks only whether a real person is in front of the camera. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/presenters/liveness_response_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-001
@subtask  ST-API03-001-BE-05
@contract C-API03-01
"""

class LivenessResponsePresenter:
    """
    @class LivenessResponsePresenter
    @story US-API03-001
    @subtask ST-API03-001-BE-05
    @contract C-API03-01
    @owasp A02 AC-SEC-API-03-16
    @owasp A02 AC-SEC-API-03-08
    In plain words: Integrator developer asks only whether a real person is in front of the camera.
    @dependencies none
    Class RTM: US-API03-001 | ST-API03-001-BE-05 | C-API03-01 | A02 AC-SEC-API-03-16; A02 AC-SEC-API-03-08
    """

    def present(self):
        """
        @method LivenessResponsePresenter.present
        @story US-API03-001
        """
        # TODO: The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only
        raise NotImplementedError

    def visible_signals(self):
        """
        @method LivenessResponsePresenter.visible_signals
        @story US-API03-001
        """
        # TODO: The reply holds no employee ID, similarity or candidate; device keys get verdict, tier, score band and reason only
        raise NotImplementedError

