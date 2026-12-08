"""
@file     apps/recognition_api/dependencies/app_guard_dependency.py
@module   Device API: guards
@description
  A route guard that hands the request to the key guard stored on the app under a given name.
  In plain words: each device route names its guard; with none installed the route answers 503 and nothing runs.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/dependencies/app_guard_dependency.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-02
"""

from fastapi import Request

from libs.common import Principal, ServiceUnavailableException


class AppGuard:
    """
    @class AppGuard
    @story US-API01-007
    @subtask ST-API01-007-BE-02
    In plain words: `AppGuard("enroll_guard")` reads `app.state.enroll_guard` (an `ApiKeyDependency`) and calls it; carries the
    mark the route inventory looks for.
    @dependencies ApiKeyDependency
    Class RTM: US-API01-007 | ST-API01-007-BE-02 | no contract
    """

    is_access_guard = True

    def __init__(self, state_name: str) -> None:
        self._name = state_name

    async def __call__(self, request: Request) -> Principal:
        guard = getattr(request.app.state, self._name, None)
        if guard is None:
            raise ServiceUnavailableException()
        return await guard(request)
