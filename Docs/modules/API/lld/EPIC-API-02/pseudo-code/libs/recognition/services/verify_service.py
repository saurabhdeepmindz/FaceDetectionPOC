"""
@file     libs/recognition/services/verify_service.py
@module   Access control
@description
  Integrator developer verifies a person against one named employee.
  In plain words: Integrator developer verifies a person against one named employee. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/verify_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-001
@subtask  ST-API02-001-BE-07
@contract C-API02-01
"""

class VerifyService:
    """
    @class VerifyService
    @story US-API02-001
    @subtask ST-API02-001-BE-07
    @contract C-API02-01
    @owasp A01 AC-SEC-API-02-16
    In plain words: Integrator developer verifies a person against one named employee.
    @dependencies none
    Class RTM: US-API02-001 | ST-API02-001-BE-07 | C-API02-01 | A01 AC-SEC-API-02-16
    """

    def verify(self):
        """
        @method VerifyService.verify
        @story US-API02-001
        """
        # TODO: step 1: Take the tenant from the key (never the body) and the checked request: group_id, external_user_id, the best photo's vector. (uses CheckPipelineService.verify)
        # TODO: step 2: Ask the repository for the similarity between the vector and the one current, active template of that employee in that group. (uses VectorSearchRepository.similarity_to_employee)
        # TODO: step 3: If there is no such active employee in this tenant, raise USER_NOT_ENROLLED. The reply is identical for an ID that exists only in another tenant (AC-SEC-API-02-16). (uses UserNotEnrolledException)
        # TODO: step 4: Hand the score to the decision step with the threshold. (uses DecisionService.decide)
        # TODO: step 5: Return matched or not matched with the score. A non-match is an ordinary result, HTTP 200. (uses VerifyResult)
        raise NotImplementedError

    def _compare(self):
        """
        @method VerifyService._compare
        @story US-API02-001
        """
        # TODO: An ID that exists only in another tenant gets the same reply as an ID that exists nowhere (USER_NOT_ENROLLED)
        raise NotImplementedError

