"""
@file     apps/admin_api/routers/employees/jobs_router.py
@module   Audit and logging
@description
  The bulk job runs photo by photo and the result report is served (server).
  In plain words: The bulk job runs photo by photo and the result report is served (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/routers/employees/jobs_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-004
@subtask  ST-TEN03-004-BE-05
@contract C-TEN03-04
"""

class jobs_router:
    """
    @class jobs_router
    @story US-TEN03-004
    @subtask ST-TEN03-004-BE-05
    @contract C-TEN03-04
    In plain words: The bulk job runs photo by photo and the result report is served (server).
    @dependencies none
    Class RTM: US-TEN03-004 | ST-TEN03-004-BE-05 | C-TEN03-04
    """

    def get_job(self):
        """
        @method jobs_router.get_job
        @story US-TEN03-004
        """
        # TODO: step 1: Guard: session valid (after sign-out the call returns UNAUTHORIZED and nothing); job id is an opaque id of the server's form, anything else is VALIDATION_FAILED (uses SessionAuthenticationService.authenticate; jobs_router.get_job)
        # TODO: step 2: Read the job and rows inside the tenant scope; a job of another tenant gives the same NOT_FOUND (uses EnrolmentJobRepository.get; BulkReportService.get_report)
        # TODO: step 3: Shape state, total, processed, accepted, refused and rows (id, name, result, reason code, hint) (uses JobReportPresenter.present)
        # TODO: step 4: Reply with no-store headers (uses NoStoreMiddleware.dispatch)
        raise NotImplementedError

