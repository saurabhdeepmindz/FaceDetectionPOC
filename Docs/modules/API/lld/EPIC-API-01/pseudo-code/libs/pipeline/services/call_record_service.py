"""
@file     libs/pipeline/services/call_record_service.py
@module   Configuration and delivery
@description
  Tenant Admin can see every enrolment in the log, including refusals and replaced faces.
  In plain words: Tenant Admin can see every enrolment in the log, including refusals and replaced faces. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/call_record_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-010
@subtask  ST-API01-010-BE-03
@contract C-API01-01
"""

class CallRecordService:
    """
    @class CallRecordService
    @story US-API01-010
    @subtask ST-API01-010-BE-03
    @contract C-API01-01
    @owasp A09 AC-SEC-API-01-10
    @owasp A09 AC-SEC-API-01-17
    In plain words: Tenant Admin can see every enrolment in the log, including refusals and replaced faces.
    @dependencies none
    Class RTM: US-API01-010 | ST-API01-010-BE-03 | C-API01-01 | A09 AC-SEC-API-01-10; A09 AC-SEC-API-01-17
    """

    def record(self):
        """
        @method CallRecordService.record
        @story US-API01-010
        """
        # TODO: step 1: Collect the outcome, reason code, stage timings and the request ID while the call runs. (uses CallRecordService._build_row)
        # TODO: step 2: Build one row: time, tenant, key prefix, group, outcome, reason code, request ID, timings. No image, no template, no employee name. (uses CallRecordService._build_row)
        # TODO: step 3: When a face was replaced, add the old and new template version numbers (not the template). (uses CallRecordService.replacement_details)
        # TODO: step 4: Write the row through the port. A write failure is raised to the operations list and is not hidden. (uses CheckLogPort.write)
        # TODO: step 5: Enrolment is not counted against the check allowance until Q-014 is answered; the usage port is called with count off. (uses UsageCounterPort.count)
        raise NotImplementedError

    def replacement_details(self):
        """
        @method CallRecordService.replacement_details
        @story US-API01-010
        """
        # TODO: One unchangeable log row per call, accepted, refused or failed, with no image or template
        raise NotImplementedError

    def _build_row(self):
        """
        @method CallRecordService._build_row
        @story US-API01-010
        """
        # TODO: One unchangeable log row per call, accepted, refused or failed, with no image or template
        raise NotImplementedError

