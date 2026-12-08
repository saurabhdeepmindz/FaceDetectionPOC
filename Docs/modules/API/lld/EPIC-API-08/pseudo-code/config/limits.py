"""
@file     config/limits.py
@module   Access control
@description
  validate_production. Defaults: 0.42; HLD 12.2 thresholds; detector 0.72; face height 18 % (20 % at enrolment); centre zone 32 %; pose 22/22/20; dominance 1.8; 600 a minute; 500 photos; 60 s.
  In plain words: validate_production. Defaults: 0.42; HLD 12.2 thresholds; detector 0.72; face height 18 % (20 % at enrolment); centre zone 32 %; pose 22/22/20; dominance 1.8; 600 a minute; 500 photos; 60 s. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/limits.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-012
@subtask  ST-API08-012-BE-02
@contract C-API08-05
"""

class LimitSettings:
    """
    @class LimitSettings
    @story US-API08-012
    @subtask ST-API08-012-BE-02
    @contract C-API08-05
    @owasp A04 AC-SEC-API-08-15
    In plain words: validate_production. Defaults: 0.42; HLD 12.2 thresholds; detector 0.72; face height 18 % (20 % at enrolment); centre zone 32 %; pose 22/22/20; dominance 1.8; 600 a minute; 500 photos; 60 s.
    @dependencies none
    Class RTM: US-API08-012 | ST-API08-012-BE-02 | C-API08-05 | A04 AC-SEC-API-08-15
    """

    def match_threshold(self):
        """
        @method LimitSettings.match_threshold
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

    def live_pass_mark(self):
        """
        @method LimitSettings.live_pass_mark
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

    def presence_limits(self):
        """
        @method LimitSettings.presence_limits
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

    def request_limit_per_minute(self):
        """
        @method LimitSettings.request_limit_per_minute
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

    def bulk_upload_max(self):
        """
        @method LimitSettings.bulk_upload_max
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

    def key_cache_seconds(self):
        """
        @method LimitSettings.key_cache_seconds
        @story US-API08-012
        """
        # TODO: A request, size or bulk limit set to zero, unlimited or disabled stops the start in production
        raise NotImplementedError

