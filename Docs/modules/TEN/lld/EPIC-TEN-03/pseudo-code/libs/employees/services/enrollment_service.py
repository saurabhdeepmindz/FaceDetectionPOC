"""
@file     libs/employees/services/enrollment_service.py
@module   Access control
@description
  Tenant Admin enrols one employee with a photo (server).
  In plain words: Tenant Admin enrols one employee with a photo (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/employees/services/enrollment_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-18
@contract C-TEN03-01
"""

class EnrollmentService:
    """
    @class EnrollmentService
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-18
    @contract C-TEN03-01
    @owasp A01 AC-SEC-TEN-10-02
    @owasp A02 AC-SEC-TEN-10-09
    @owasp A09 AC-SEC-TEN-10-11
    In plain words: Tenant Admin enrols one employee with a photo (server).
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-18 | C-TEN03-01 | A01 AC-SEC-TEN-10-02; A02 AC-SEC-TEN-10-09; A09 AC-SEC-TEN-10-11
    """

    def enrol_single(self):
        """
        @method EnrollmentService.enrol_single
        @story US-TEN03-001
        """
        # TODO: step 1: Guard: valid session, role employees.enrol (Tenant Admin only), tenant writable; a Viewer or platform user is refused and a security-log entry is written (uses SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed; tenant_writable_dependency)
        # TODO: step 2: Body size and rate limit (picture up to 12 MB, 413 above; uploads per minute) (uses BodySizeMiddleware.dispatch; RateLimitService.check)
        # TODO: step 3: Require the Idempotency-Key; a repeat with the same key returns the first reply (uses IdempotencyService.run_once)
        # TODO: step 4: Validate employee_id (1 to 64 of letters, digits, dot, dash, underscore), name (1 to 100, no markup), group_id; refuse unknown fields (uses EnrolEmployeeRequest.validate_text)
        # TODO: step 5: Decode the photo and check it by content (JPEG or PNG), size, picture dimensions, not damaged; unsafe file name refused (uses EnrolEmployeeRequest.validate_photo_base64; PhotoValidationService.check_photo)
        # TODO: step 6: Resolve the group inside the tenant; it must exist and be active (uses EnrollmentService.resolve_group; GroupDirectoryPort.get_group)
        # TODO: step 7: Refuse an employee id that already exists in the tenant (uses EmployeeRepository.exists_in_tenant)
        # TODO: step 8: Run the gate on the photo in memory (single-photo mode, tier 1) (uses QualityGatePort.assess)
        # TODO: step 9: One unit of work: insert the employee, insert the face record (is_current), write the audit entry; commit (uses UnitOfWork.begin; EmployeeRepository.insert_employee; FaceTemplateRepository.add_current; AuditService.record)
        # TODO: step 10: Drop the photo bytes; present quality figures and tier only (uses EnrolPresenter.present)
        # TODO: step 11: On a refusal write an audit entry (enrol_refused) without the picture (uses AuditService.record)
        raise NotImplementedError

    def resolve_group(self):
        """
        @method EnrollmentService.resolve_group
        @story US-TEN03-001
        """
        # TODO: A group, employee or job of another tenant is never created in, changed or returned; the answer matches 'not found'
        raise NotImplementedError

class EnrollmentService:
    """
    @class EnrollmentService
    @story US-TEN03-002
    @subtask ST-TEN03-002-BE-04
    @contract C-TEN03-02
    @owasp A01 AC-SEC-TEN-10-02
    @owasp A02 AC-SEC-TEN-10-09
    @owasp A09 AC-SEC-TEN-10-11
    In plain words: Tenant Admin replaces an employee's photo (server).
    @dependencies none
    Class RTM: US-TEN03-002 | ST-TEN03-002-BE-04 | C-TEN03-02 | A01 AC-SEC-TEN-10-02; A02 AC-SEC-TEN-10-09; A09 AC-SEC-TEN-10-11
    """

    def replace_photo(self):
        """
        @method EnrollmentService.replace_photo
        @story US-TEN03-002
        """
        # TODO: step 1: Guard, size, rate, idempotency, photo checks: as 6.1 steps 1 to 5; employee_id in the path is validated before any lookup (uses RolePermissionPolicy.is_allowed; IdempotencyService.run_once; PhotoValidationService.check_photo)
        # TODO: step 2: Read the employee inside the tenant scope; absent or of another tenant gives the same NOT_FOUND (uses EmployeeRepository.get)
        # TODO: step 3: Run the gate in memory (uses QualityGatePort.assess)
        # TODO: step 4: One unit of work: mark the old record not current, add the new current record, write the audit entry (photo_replaced) (uses FaceTemplateRepository.supersede_current; FaceTemplateRepository.add_current; AuditService.record)
        # TODO: step 5: Reply quality and tier; drop the photo (uses ReplacePhotoResponse)
        raise NotImplementedError

