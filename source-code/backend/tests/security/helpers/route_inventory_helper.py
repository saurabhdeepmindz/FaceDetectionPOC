"""
@file     tests/security/helpers/route_inventory_helper.py
@module   Access control
@description
  RouteInventoryHelper: lists the routes of an app and says which have a guard.
  In plain words: walks the routes of an app and tells which are open without being on the public list.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/route_inventory_helper.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-10
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

# A guard is a dependency that carries `is_access_guard = True`, or one of the two guard classes by name.
GUARD_MARK = "is_access_guard"
GUARD_CLASS_NAMES = frozenset({"ApiKeyDependency", "SessionDependency"})
IGNORED_METHODS = frozenset({"HEAD", "OPTIONS"})


@dataclass(frozen=True)
class RouteEntry:
    """One method and path of an app, and whether a guard sits on it."""

    method: str
    path: str
    guarded: bool


def _is_guard(call: Any) -> bool:
    if call is None:
        return False
    return bool(getattr(call, GUARD_MARK, False)) or type(call).__name__ in GUARD_CLASS_NAMES


def _has_guard(dependant: Any) -> bool:
    if dependant is None:
        return False
    if _is_guard(getattr(dependant, "call", None)):
        return True
    return any(_has_guard(child) for child in getattr(dependant, "dependencies", ()))


class RouteInventoryHelper:
    """
    @class RouteInventoryHelper
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-10
    @owasp A01 AC-SEC-PLT-01
    In plain words: lists every route of an app and reports the open ones that are not public.
    @dependencies PublicRoutePolicy (passed in)
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-10 | no contract | A01 AC-SEC-PLT-01
    """

    def list_routes(self, app: Any) -> list[RouteEntry]:
        """
        @method RouteInventoryHelper.list_routes
        @story US-SEC01-001
        One entry per method and path; routes that are not API routes (docs pages, mounts) count as unguarded.
        """
        entries: list[RouteEntry] = []
        self._walk(app.routes, "", False, entries)
        return entries

    def _walk(self, routes: Any, prefix: str, inherited: bool, entries: list[RouteEntry]) -> None:
        """Adds the routes of `routes`; a router included with a prefix or guard dependencies is opened up
        (newer FastAPI keeps an included router as one object until a request arrives)."""
        for route in routes:
            context = getattr(route, "include_context", None)
            if context is not None:
                extra = inherited or any(_is_guard(getattr(d, "dependency", None)) for d in context.dependencies)
                self._walk(route.original_router.routes, prefix + (context.prefix or ""), extra, entries)
                continue
            methods = getattr(route, "methods", None) or {"GET"}
            guarded = inherited or _has_guard(getattr(route, "dependant", None))
            for method in sorted(set(methods) - IGNORED_METHODS):
                entries.append(RouteEntry(method, prefix + route.path, guarded))

    def unguarded(self, app: Any, public_policy: Any) -> list[RouteEntry]:
        """
        @method RouteInventoryHelper.unguarded
        @story US-SEC01-001
        The routes with no guard that are not on the written public list; an empty list means the app passes.
        """
        return [
            entry
            for entry in self.list_routes(app)
            if not entry.guarded and not public_policy.is_public(entry.method, entry.path)
        ]
