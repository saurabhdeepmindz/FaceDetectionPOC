"""
@file     apps/recognition_api/dependencies/delete_scope_dependency.py
@module   Access control
@description
  DeleteScopeDependency; suggested require_delete_scope. Calls RolePermissionPolicy.is_allowed for face_data.delete; administrator-scope key only (TBD-API07-B04).
  In plain words: DeleteScopeDependency; suggested require_delete_scope. Calls RolePermissionPolicy.is_allowed for face_data.delete; administrator-scope key only (TBD-API07-B04). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/apps/recognition_api/dependencies/delete_scope_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-001
@subtask  ST-API07-001-BE-05
@contract C-API07-01
"""

class DeleteScopeDependency:
    """
    @class DeleteScopeDependency
    @story US-API07-001
    @subtask ST-API07-001-BE-05
    @contract C-API07-01
    In plain words: part of DeleteScopeDependency; suggested require_delete_scope. Calls RolePermissionPolicy.is_allowed for face_data.delete; administrator-scope key only (TBD-API07-B04).
    @dependencies none
    Class RTM: US-API07-001 | ST-API07-001-BE-05 | C-API07-01
    """

    def run(self):
        """
        @method DeleteScopeDependency.run
        @story US-API07-001
        """
        # TODO: steps of DeleteScopeDependency.run as the LLD slice describes them
        raise NotImplementedError

class suggested:
    """
    @class suggested
    @story US-API07-001
    @subtask ST-API07-001-BE-05
    @contract C-API07-01
    In plain words: part of DeleteScopeDependency; suggested require_delete_scope. Calls RolePermissionPolicy.is_allowed for face_data.delete; administrator-scope key only (TBD-API07-B04).
    @dependencies none
    Class RTM: US-API07-001 | ST-API07-001-BE-05 | C-API07-01
    """

    def run(self):
        """
        @method suggested.run
        @story US-API07-001
        """
        # TODO: steps of suggested.run as the LLD slice describes them
        raise NotImplementedError

