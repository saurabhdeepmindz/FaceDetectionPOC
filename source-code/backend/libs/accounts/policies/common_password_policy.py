"""
@file     libs/accounts/policies/common_password_policy.py
@module   Session and credentials
@description
  Reads the bundled list of common and breached passwords (SecLists top 10,000 plus a starter set) and says whether a password is on it.
  In plain words: a password that thousands of people already use is refused; the list is read once; a missing list stops the service rather than allowing everything.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/common_password_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-014
@subtask  ST-SEC01-014-BE-04
@owasp   A07 AC-SEC-PLT-41
"""
import unicodedata
from collections.abc import Iterable
from functools import lru_cache
from pathlib import Path

BUNDLED_LIST = Path(__file__).resolve().parents[3] / "config" / "common_passwords.txt"


def _key(value: str) -> str:
    return unicodedata.normalize("NFKC", value).strip().lower()


@lru_cache(maxsize=4)
def _read(path: str) -> frozenset[str]:
    words = frozenset(k for k in (_key(line) for line in Path(path).read_text(encoding="utf-8").splitlines()) if k)
    if not words:
        raise ValueError("the common password list is empty")
    return words


class CommonPasswordPolicy:
    """
    @class CommonPasswordPolicy
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-04
    @owasp A07 AC-SEC-PLT-41
    In plain words: says whether a password is on the common list; letter case and surrounding spaces do not matter.
    @dependencies none
    Class RTM: US-SEC01-014 | ST-SEC01-014-BE-04 | no contract | A07 AC-SEC-PLT-41
    """

    def __init__(self, passwords: Iterable[str] | None = None) -> None:
        if passwords is None:
            self._words = _read(str(BUNDLED_LIST))
        else:
            self._words = frozenset(k for k in (_key(p) for p in passwords) if k)

    @classmethod
    def from_file(cls, path: Path | str) -> "CommonPasswordPolicy":
        """A policy over another list file; a missing or empty file is an error, never an empty list."""
        return cls(_read(str(Path(path))))

    def size(self) -> int:
        """
        @method CommonPasswordPolicy.size
        @story US-SEC01-014
        How many passwords the list holds.
        """
        return len(self._words)

    def is_common(self, password: object) -> bool:
        """
        @method CommonPasswordPolicy.is_common
        @story US-SEC01-014
        True when the password is on the list; anything that is not a text is not on it.
        """
        if not isinstance(password, str):
            return False
        key = _key(password)
        return bool(key) and key in self._words
