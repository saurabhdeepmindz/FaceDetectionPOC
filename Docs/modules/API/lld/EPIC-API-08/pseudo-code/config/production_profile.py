"""
@file     config/production_profile.py
@module   Configuration and delivery
@description
  _secure_transport_on. Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty.
  In plain words: _secure_transport_on. Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/production_profile.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-005
@subtask  ST-API08-005-BE-06
@contract C-API08-05
"""

class ProductionProfile:
    """
    @class ProductionProfile
    @story US-API08-005
    @subtask ST-API08-005-BE-06
    @contract C-API08-05
    @owasp A05 AC-SEC-API-08-05
    In plain words: _secure_transport_on. Collects every problem and returns the list; the loader (story 012) refuses to start when the list is not empty.
    @dependencies none
    Class RTM: US-API08-005 | ST-API08-005-BE-06 | C-API08-05 | A05 AC-SEC-API-08-05
    """

    def check(self):
        """
        @method ProductionProfile.check
        @story US-API08-005
        """
        # TODO: step 1: Return an empty list outside production. (uses AppSettings.environment)
        # TODO: step 2: `_no_default_credentials`: every credential field must come from the secret source; any value equal to a known default (or the sandbox tenant's key outside the sandbox) is a problem (control A05). (uses SecretSource.read)
        # TODO: step 3: `_docs_off`: documentation endpoints must be off (control A05). (uses AppSettings.docs_enabled)
        # TODO: step 4: `_secure_transport_on`: `TransportSettings.require_https` must be true (EPIC-API-07). (uses TransportSettings)
        # TODO: step 5: Return the list; the caller names each setting and stops. (uses SettingsLoader.load_settings)
        raise NotImplementedError

    def _no_default_credentials(self):
        """
        @method ProductionProfile._no_default_credentials
        @story US-API08-005
        """
        # TODO: Production profile is closed: no default credentials, docs off, non-root, least privilege
        raise NotImplementedError

    def _docs_off(self):
        """
        @method ProductionProfile._docs_off
        @story US-API08-005
        """
        # TODO: Production profile is closed: no default credentials, docs off, non-root, least privilege
        raise NotImplementedError

