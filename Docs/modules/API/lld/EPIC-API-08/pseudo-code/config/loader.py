"""
@file     config/loader.py
@module   Access control
@description
  _collect_problems. Owner of C-API08-05; the only way the apps get settings.
  In plain words: _collect_problems. Owner of C-API08-05; the only way the apps get settings. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/loader.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-012
@subtask  ST-API08-012-BE-03
@contract C-API08-05
"""

class SettingsLoader:
    """
    @class SettingsLoader
    @story US-API08-012
    @subtask ST-API08-012-BE-03
    @contract C-API08-05
    @owasp A05 AC-SEC-API-08-14
    In plain words: _collect_problems. Owner of C-API08-05; the only way the apps get settings.
    @dependencies none
    Class RTM: US-API08-012 | ST-API08-012-BE-03 | C-API08-05 | A05 AC-SEC-API-08-14
    """

    def load_settings(self):
        """
        @method SettingsLoader.load_settings
        @story US-API08-012
        """
        # TODO: step 1: Read the environment through `FdapiSettings` (the only reader). (uses FdapiSettings)
        # TODO: step 2: Build `AppSettings`, `AuthSettings`, `DatabaseSettings`, `CacheSettings`, `ModelSettings`, `LimitSettings`; a missing or non-numeric value is a problem naming the setting (control A05). (uses settings classes of slices 6.5 and 6.12)
        # TODO: step 3: `LimitSettings.validate_production`: a request, size or bulk limit of zero, unlimited or disabled is a problem in production (control A04, blue). (uses LimitSettings.validate_production)
        # TODO: step 4: `ProductionProfile.check` adds its problems. (uses ProductionProfile.check)
        # TODO: step 5: `_collect_problems` returns all of them; when not empty raise one start-up error that lists them; the service stops and no default is used. (uses standard failure body (no stack, no secret))
        raise NotImplementedError

