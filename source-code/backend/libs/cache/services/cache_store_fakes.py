"""
@file     libs/cache/services/cache_store_fakes.py
@module   Input handling
@description
  In-memory stand-in of the cache store with a movable clock, for unit tests.
  In plain words: a dictionary that forgets entries when their time limit has passed.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/cache_store_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011, US-SEC01-001
@subtask  ST-SEC01-011-BE-05
"""
class InMemoryCacheStore:
    """
    @class InMemoryCacheStore
    @story US-SEC01-011, US-SEC01-001
    @subtask ST-SEC01-011-BE-05
    In plain words: a dictionary with time limits; tests move `now` by hand.
    @dependencies none
    Class RTM: US-SEC01-011, US-SEC01-001 | ST-SEC01-011-BE-05 | no contract
    """

    def __init__(self) -> None:
        self.now = 0.0
        self.fail = False
        self._data: dict[str, tuple[str, float]] = {}

    def get(self, name: str) -> str | None:
        self._check()
        item = self._data.get(name)
        if item is None or item[1] <= self.now:
            return None
        return item[0]

    def set(self, name: str, value: str, ttl: int) -> None:
        self._check()
        self._data[name] = (value, self.now + ttl)

    def delete(self, name: str) -> None:
        self._check()
        self._data.pop(name, None)

    def take(self, name: str) -> str | None:
        self._check()
        item = self._data.pop(name, None)
        return None if item is None or item[1] <= self.now else item[0]

    def incr(self, name: str, ttl: int) -> tuple[int, int]:
        self._check()
        item = self._data.get(name)
        if item is None or item[1] <= self.now:
            self._data[name] = ("1", self.now + ttl)
            return 1, ttl
        count = int(item[0]) + 1
        self._data[name] = (str(count), item[1])
        return count, max(1, int(item[1] - self.now + 0.999))

    def _check(self) -> None:
        if self.fail:
            raise ConnectionError("store down")
