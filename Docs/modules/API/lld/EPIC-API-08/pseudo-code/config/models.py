"""
@file     config/models.py
@module   Configuration and delivery
@description
  Closed production configuration and encryption settings.
  In plain words: Closed production configuration and encryption settings. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/models.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-005
@subtask  ST-API08-005-BE-05
@contract C-API08-05
"""

class ModelSettings:
    """
    @class ModelSettings
    @story US-API08-005
    @subtask ST-API08-005-BE-05
    @contract C-API08-05
    In plain words: Closed production configuration and encryption settings.
    @dependencies none
    Class RTM: US-API08-005 | ST-API08-005-BE-05 | C-API08-05
    """

    def model_dir(self):
        """
        @method ModelSettings.model_dir
        @story US-API08-005
        """
        # TODO: steps of ModelSettings.model_dir as the LLD slice describes them
        raise NotImplementedError

    def embed_model_version(self):
        """
        @method ModelSettings.embed_model_version
        @story US-API08-005
        """
        # TODO: steps of ModelSettings.embed_model_version as the LLD slice describes them
        raise NotImplementedError

