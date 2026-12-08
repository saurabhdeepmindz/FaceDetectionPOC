"""
@file     libs/privacy/models/deletion_record_model.py
@module   Session and credentials
@description
  DeletionRecordModel. Table deletion_records: id; suggested column requested_by_type (user or key, TBD-API07-B06).
  In plain words: DeletionRecordModel. Table deletion_records: id; suggested column requested_by_type (user or key, TBD-API07-B06). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/privacy/models/deletion_record_model.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-003
@subtask  ST-API07-003-BE-07
@contract C-API07-03
"""

class deletion_record_model:
    """
    @class deletion_record_model
    @story US-API07-003
    @subtask ST-API07-003-BE-07
    @contract C-API07-03
    In plain words: DeletionRecordModel. Table deletion_records: id; suggested column requested_by_type (user or key, TBD-API07-B06).
    @dependencies none
    Class RTM: US-API07-003 | ST-API07-003-BE-07 | C-API07-03
    """

    def tenant_id(self):
        """
        @method deletion_record_model.tenant_id
        @story US-API07-003
        """
        # TODO: steps of deletion_record_model.tenant_id as the LLD slice describes them
        raise NotImplementedError

    def external_user_id(self):
        """
        @method deletion_record_model.external_user_id
        @story US-API07-003
        """
        # TODO: steps of deletion_record_model.external_user_id as the LLD slice describes them
        raise NotImplementedError

    def requested_by(self):
        """
        @method deletion_record_model.requested_by
        @story US-API07-003
        """
        # TODO: steps of deletion_record_model.requested_by as the LLD slice describes them
        raise NotImplementedError

    def completed_at(self):
        """
        @method deletion_record_model.completed_at
        @story US-API07-003
        """
        # TODO: steps of deletion_record_model.completed_at as the LLD slice describes them
        raise NotImplementedError

    def scope(self):
        """
        @method deletion_record_model.scope
        @story US-API07-003
        """
        # TODO: steps of deletion_record_model.scope as the LLD slice describes them
        raise NotImplementedError

