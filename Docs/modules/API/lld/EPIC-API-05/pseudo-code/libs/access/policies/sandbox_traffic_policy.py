"""
@file     libs/access/policies/sandbox_traffic_policy.py
@module   Front-end shared pieces
@description
  Test keys: sample data only, not counted, marked as test.
  In plain words: Test keys: sample data only, not counted, marked as test. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/libs/access/policies/sandbox_traffic_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-008
@subtask  ST-API05-008-BE-02
@contract C-API05-08, C-TEN-07, C-TEN07-04
"""

class SandboxTrafficPolicy:
    """
    @class SandboxTrafficPolicy
    @story US-API05-008
    @subtask ST-API05-008-BE-02
    @contract C-API05-08, C-TEN-07, C-TEN07-04
    @owasp A01 AC-SEC-API-05-14
    In plain words: Test keys: sample data only, not counted, marked as test.
    @dependencies TenantScopeService.scope_for
    Class RTM: US-API05-008 | ST-API05-008-BE-02 | C-API05-08, C-TEN-07, C-TEN07-04 | A01 AC-SEC-API-05-14
    """

    def is_test(self):
        """
        @method SandboxTrafficPolicy.is_test
        @story US-API05-008
        """
        # TODO: step 1: Return the `is_test` flag of the key context.
        raise NotImplementedError

    def counts_in_usage(self):
        """
        @method SandboxTrafficPolicy.counts_in_usage
        @story US-API05-008
        """
        # TODO: step 1: Return false for a test key. The pipeline of EPIC-API-02 skips the usage increment (AC-API-05-18). (uses `SandboxTrafficPolicy.is_test`)
        raise NotImplementedError

    def log_marker(self):
        """
        @method SandboxTrafficPolicy.log_marker
        @story US-API05-008
        """
        # TODO: step 1: Return the marker `is_test = true` that `CheckLogService.write` stores; the log read of EPIC-TEN-07 shows it. Control (A01, AC-SEC-API-05-14): live and sample data never mix because the sandbox tenant has its own rows; a test key that names a live employee gets `NOT_FOUND`, and the reverse. (uses `TenantScopeService.scope_for`)
        raise NotImplementedError

