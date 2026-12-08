"""
@file     apps/recognition_api/presenters/enroll_response_presenter.py
@module   Access control
@description
  Integrator developer enrols an employee with one photo or a burst.
  In plain words: Integrator developer enrols an employee with one photo or a burst. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/presenters/enroll_response_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-001
@subtask  ST-API01-001-BE-05
@contract C-API01-01
"""

class EnrollResponsePresenter:
    """
    @class EnrollResponsePresenter
    @story US-API01-001
    @subtask ST-API01-001-BE-05
    @contract C-API01-01
    @owasp A02 AC-SEC-API-01-08
    In plain words: Integrator developer enrols an employee with one photo or a burst.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-05 | C-API01-01 | A02 AC-SEC-API-01-08
    """

    def present(self):
        """
        @method EnrollResponsePresenter.present
        @story US-API01-001
        """
        # TODO: No template, vector, photo or key secret in any reply; the presenter builds the reply from named fields only
        raise NotImplementedError

