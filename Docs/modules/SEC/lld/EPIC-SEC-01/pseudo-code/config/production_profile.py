"""
@file     config/production_profile.py
@module   Configuration and delivery
@description
  stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
  In plain words: stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/config/production_profile.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-022, US-SEC01-020
@subtask  ST-SEC01-022-BE-01
"""

class ProductionProfileValidator:
    """
    @class ProductionProfileValidator
    @story US-SEC01-022, US-SEC01-020
    @subtask ST-SEC01-022-BE-01
    @owasp A05 AC-SEC-PLT-27
    In plain words: stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-022, US-SEC01-020 | ST-SEC01-022-BE-01 | no contract | A05 AC-SEC-PLT-27
    """

    def validate(self, settings):
        """
        @method ProductionProfileValidator.validate
        @story US-SEC01-022, US-SEC01-020
        """
        # TODO: step 1: Stop start-up in production when: debug on; `/docs`, `/redoc` or `/openapi.json` on; a secret equals an example value; a wildcard origin; database `sslmode` below `verify-full`; Redis without TLS; HSTS off (uses `SecuritySettings`)
        raise NotImplementedError

