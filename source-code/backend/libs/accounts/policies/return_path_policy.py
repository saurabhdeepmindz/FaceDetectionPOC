"""
@file     libs/accounts/policies/return_path_policy.py
@module   Access control
@description
  ReturnPathPolicy: where the browser goes after sign-in.
  In plain words: the page asked for is used only if it is a console page of this site that the role may open; otherwise the landing page of the role (no open redirect).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/policies/return_path_policy.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-06
@contract C-LGN01-02
"""
import re
from collections.abc import Callable

from libs.accounts.enums.admin_role_enum import AdminRole

SAFE_PATH = re.compile(r"/[A-Za-z0-9/_\-.~%]*(\?[A-Za-z0-9=&_\-.~%]*)?\Z")
MAX_LENGTH = 200


class ReturnPathPolicy:
    """
    @class ReturnPathPolicy
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-06
    @contract C-LGN01-02
    @owasp A01 AC-SEC-LGN-01-12
    In plain words: `is_console_path(path)` is true only for a path on this site (starts with one slash; no scheme, host, backslash, dot-dot or control character).
    `choose_redirect(role, return_to)` gives `return_to` when that is a console path equal to a page of the role or under it, else the landing page of the role.
    The two lookups (landing page, pages of a role) are passed in, so the library does not import the config file.
    @dependencies AdminRole
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-06 | C-LGN01-02 | A01 AC-SEC-LGN-01-12
    """

    def __init__(self, landing_for: Callable[[AdminRole], str | None], pages_for: Callable[[AdminRole], tuple[str, ...]]) -> None:
        self._landing, self._pages = landing_for, pages_for

    @staticmethod
    def is_console_path(path: object) -> bool:
        """A path on this site only; anything that could leave the site or climb out of a folder is refused."""
        if not isinstance(path, str) or not 1 <= len(path) <= MAX_LENGTH or SAFE_PATH.match(path) is None:
            return False
        return not path.startswith("//") and ".." not in path and "%2e" not in path.lower() and "%2f" not in path.lower() and "%5c" not in path.lower()

    def choose_redirect(self, role: AdminRole, return_to: object = None) -> str | None:
        """The page to open after sign-in; None only for a role without a landing page (the caller refuses)."""
        landing = self._landing(role)
        if landing is None or not self.is_console_path(return_to):
            return landing
        path = str(return_to).split("?", 1)[0].rstrip("/") or "/"
        allowed = any(path == page or path.startswith(page + "/") for page in self._pages(role))
        return str(return_to) if allowed else landing
