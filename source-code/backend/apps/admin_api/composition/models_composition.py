"""
@file     apps/admin_api/composition/models_composition.py
@module   Platform models and parameters
@description
  Builds the models and parameters route from the settings.
  In plain words: reads the default parameters from the settings of the platform and hands them to the read-only route; no database is used.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001
@subtask  ST-PLT05-001-BE-03
@contract C-PLT05-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Request

from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from apps.admin_api.routers.platform_models import build_models_router
from config.enrolment import EnrolmentSettings
from config.liveness import LivenessSettings
from config.models import ModelSettings
from config.presence_gate import PresenceGateSettings
from config.recognition import RecognitionSettings
from config.security_settings import SecuritySettings
from libs.access import RolePermissionPolicy
from libs.common import Principal
from libs.ml_runtime import ModelCatalogueService


class ModelsComposition:
    """
    @class ModelsComposition
    @story US-PLT05-001
    @subtask ST-PLT05-001-BE-03
    @contract C-PLT05-01
    In plain words: `routers()` gives the models and parameters router; the figures come from the same settings classes the device API reads.
    @dependencies ModelCatalogueService, PlatformRoleDependency
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-03 | C-PLT05-01 | no owasp
    """

    def __init__(self, settings: SecuritySettings, principal_of: Callable[[Request], Awaitable[Principal]]) -> None:
        self._settings, self._principal_of = settings, principal_of

    def routers(self) -> list[APIRouter]:
        catalogue = ModelCatalogueService(self._settings.pipeline_stand_ins, ModelSettings(), RecognitionSettings(), PresenceGateSettings(), EnrolmentSettings(),
                                          LivenessSettings(), self._settings.max_image_megabytes)
        return [build_models_router(catalogue.describe, PlatformRoleDependency(RolePermissionPolicy()), self._principal_of)]
