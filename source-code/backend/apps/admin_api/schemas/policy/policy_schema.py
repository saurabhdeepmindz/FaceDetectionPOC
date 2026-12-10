"""
@file     apps/admin_api/schemas/policy_schema.py
@module   Match policy
@description
  PolicySaveSchema.
  In plain words: the four values of the save, exactly these names and no more; the ranges are checked by the service.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-002
@subtask  ST-TEN06-002-BE-01
@contract C-TEN06-02
"""
from pydantic import StrictFloat, StrictInt

from libs.common import StrictRequestModel


class PolicySaveSchema(StrictRequestModel):
    """
    @class PolicySaveSchema
    @story US-TEN06-002
    @subtask ST-TEN06-002-BE-01
    In plain words: numbers only (a text or true/false is refused); a whole number is accepted for the two decimal fields.
    """

    match_threshold: StrictInt | StrictFloat
    min_face_px: StrictInt | StrictFloat
    max_head_angle_deg: StrictInt | StrictFloat
    liveness_threshold: StrictInt | StrictFloat
