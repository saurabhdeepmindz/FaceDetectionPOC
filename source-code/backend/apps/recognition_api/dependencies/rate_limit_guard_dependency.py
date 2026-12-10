"""
@file     apps/recognition_api/dependencies/rate_limit_guard_dependency.py
@module   Device API: live person
@description
  Counts one hit of the calling key before a route does its work.
  In plain words: reads `app.state.rate_limiter` (a RateLimitDependency); missing means 503, over the limit means 429.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/dependencies/rate_limit_guard_dependency.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-08
@contract C-API03-02
"""

from fastapi import Request, Response

from libs.common import Principal, ServiceUnavailableException

LIMIT_HEADERS = ("X-RateLimit-Limit", "X-RateLimit-Remaining")


def limit_headers(response: Response) -> dict[str, str]:
    """The rate-limit headers the guard put on the injected response; a route that builds its own response copies them across."""
    return {name: response.headers[name] for name in LIMIT_HEADERS if name in response.headers}


class RateLimitGuard:
    """
    @class RateLimitGuard
    @story US-API03-006
    @subtask ST-API03-006-BE-08
    @contract C-API03-02
    @owasp A04 AC-SEC-API-03-19
    In plain words: `await RateLimitGuard()(request, principal, response)` counts one hit for the key; a flood is refused 429 by the limiter.
    @dependencies RateLimitDependency (installed on app.state.rate_limiter)
    Class RTM: US-API03-006 | ST-API03-006-BE-08 | C-API03-02 | A04 AC-SEC-API-03-19
    """

    def __init__(self, state_name: str = "rate_limiter") -> None:
        self._name = state_name

    async def __call__(self, request: Request, principal: Principal, response: Response) -> None:
        limiter = getattr(request.app.state, self._name, None)
        if limiter is None:
            raise ServiceUnavailableException()
        await limiter(principal, response)
        request.state.rate_limit_headers = limit_headers(response)  # kept so an error answer can carry them too
