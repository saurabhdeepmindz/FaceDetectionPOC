"""
@file     apps/recognition_api/presenters/base_presenter.py
@module   Audit and logging
@description
  returns only listed fields, then.
  In plain words: returns only listed fields, then. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/presenters/base_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-03
"""

class BasePresenter:
    """
    @class BasePresenter
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-03
    In plain words: returns only listed fields, then.
    @dependencies none
    Class RTM: US-SEC01-017 | ST-SEC01-017-BE-03 | no contract
    """

    def present(self, model, allowed_fields):
        """
        @method BasePresenter.present
        @story US-SEC01-017
        """
        # TODO: steps of BasePresenter.present as the LLD slice describes them
        raise NotImplementedError

