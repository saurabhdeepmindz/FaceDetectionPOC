

from typing import Any

try:  # locust is only needed to run the plan; the helpers below work without it
    from locust import HttpUser, between, task
except ImportError:  # pragma: no cover - the plan is run by hand with locust installed
    HttpUser = object  # type: ignore[assignment,misc]

    def between(low: float, high: float) -> Any:
        return None

    def task(weight: int = 1):
        return lambda fn: fn

PHOTOS = ["QUJD", "REVG", "R0hJ"]
GROUP = "site-1"
API_KEY = "set-with-the-FDAPI_LOAD_KEY-variable"


def recall_at_k(found: list[str], exact: list[str]) -> float:
    """Share of the exact top answers the search also found (0 to 1); an empty exact list counts as 0."""
    return len(set(found) & set(exact)) / len(exact) if exact else 0.0


def percentile_of(values: list[float], share: float) -> float:
    """Nearest-rank percentile of a list (share 0 to 1)."""
    ordered = sorted(values)
    rank = max(1, -(-round(share * 1000) * len(ordered) // 1000))
    return ordered[min(rank, len(ordered)) - 1]


class VerifyIdentifyUser(HttpUser):  # type: ignore[misc,valid-type]
    """
    @class VerifyIdentifyUser
    @story US-API02-017
    @subtask ST-API02-017-IN-03
    @contract C-API02-01, C-API02-02
    In plain words: one terminal; waits 40 to 66 ms between calls so a few users give 15 to 25 checks a second; one in four calls is verify, the rest identify.
    @dependencies locust (run by hand)
    Class RTM: US-API02-017 | ST-API02-017-IN-03 | C-API02-01, C-API02-02
    """

    wait_time = between(0.04, 0.066)

    @task(3)
    def identify(self) -> None:
        """
        @method VerifyIdentifyUser.identify
        @story US-API02-017
        """
        self.client.post("/v1/faces/identify", json={"group_id": GROUP, "frames": PHOTOS}, headers={"X-API-Key": API_KEY})

    @task(1)
    def verify(self) -> None:
        """
        @method VerifyIdentifyUser.verify
        @story US-API02-017
        """
        self.client.post("/v1/faces/verify", json={"group_id": GROUP, "external_user_id": "E-1", "frames": PHOTOS}, headers={"X-API-Key": API_KEY})


class TestLocustfile:
    """
    @class TestLocustfile
    @story US-API02-017
    @subtask ST-API02-017-IN-03
    In plain words: the helpers of the plan work without locust.
    """

    def test_helpers(self):
        """
        @tc TC-API02-017-P03
        @story US-API02-017
        """
        assert recall_at_k(["a", "b"], ["a", "c"]) == 0.5 and recall_at_k(["a"], []) == 0.0
        assert percentile_of([3.0, 1.0, 2.0], 0.5) == 2.0
        assert VerifyIdentifyUser.wait_time is None or callable(VerifyIdentifyUser.wait_time)
