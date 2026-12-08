"""
@file     apps/recognition_api/routers/enrollment/faces_router.py
@module   Access control
@description
  Integrator developer enrols an employee with one photo or a burst.
  In plain words: Integrator developer enrols an employee with one photo or a burst. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/routers/enrollment/faces_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-001
@subtask  ST-API01-001-BE-01
@contract C-API01-01
"""

class faces_router:
    """
    @class faces_router
    @story US-API01-001
    @subtask ST-API01-001-BE-01
    @contract C-API01-01
    In plain words: Integrator developer enrols an employee with one photo or a burst.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-01 | C-API01-01
    """

    def enroll(self):
        """
        @method faces_router.enroll
        @story US-API01-001
        """
        # TODO: step 1: Guards run first: key, tenant, rate limit, body size (platform; section 6.4). (uses api_key_dependency.require_api_key; tenant_dependency.require_tenant; rate_limit_dependency.require_rate_limit)
        # TODO: step 2: Reserve the Idempotency-Key when one is sent; return the stored reply when it is a repeat (US-API01-006). (uses idempotency_dependency.require_idempotency)
        # TODO: step 3: Validate headers and body. First failure gives 400 with the field name; unknown fields are refused. (uses EnrollRequest (Pydantic); PhotoInput.check_photos)
        # TODO: step 4: Build the command from the validated request plus the tenant and key taken from the key. (uses EnrollRequest.to_command)
        # TODO: step 5: One service call: gate, live person, embed, store. (uses EnrollmentPipelineService.enroll)
        # TODO: step 6: Shape the reply; the headers are added by the middleware; complete the idempotency record. (uses EnrollResponsePresenter.present; idempotency_dependency.complete_idempotency)
        raise NotImplementedError

