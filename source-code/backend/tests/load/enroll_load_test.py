"""
@file     tests/load/enroll_load_test.py
@module   Device API: enrolment
@description
  Times a run of enrol requests and reports mean, p50, p95, p99 and the stage times.
  In plain words: `python -m tests.load.enroll_load_test 1000` prints the report; on stand-ins it measures the software only, not the models.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/load/enroll_load_test.py
@lld-synced v0.1
@status   built
@story    US-API01-015
@subtask  ST-API01-015-IN-02
"""
import statistics
import sys
import time
from dataclasses import dataclass, field

from tests.security.helpers.enroll_app_kit import body, build

WARM_UP = 20


@dataclass(frozen=True)
class LoadReport:
    """What a run found: how many were sent and succeeded, the figures of the whole call in milliseconds, and the mean of each stage."""

    sent: int
    succeeded: int
    mean_ms: float
    p50_ms: float
    p95_ms: float
    p99_ms: float
    stage_mean_ms: dict = field(default_factory=dict)

    def text(self) -> str:
        stages = ", ".join(f"{name} {value:.2f}" for name, value in self.stage_mean_ms.items())
        return (f"enrol load run: {self.succeeded}/{self.sent} succeeded; mean {self.mean_ms:.2f} ms, p50 {self.p50_ms:.2f}, "
                f"p95 {self.p95_ms:.2f}, p99 {self.p99_ms:.2f}; stage means (ms): {stages}")


def percentile(sorted_values: list[float], share: float) -> float:
    """The nearest-rank percentile of an ordered list (share 0 to 1)."""
    if not sorted_values:
        raise ValueError("no values")
    rank = max(1, -(-int(round(share * 1000)) * len(sorted_values) // 1000))
    return sorted_values[min(rank, len(sorted_values)) - 1]


class EnrollLoadScript:
    """
    @class EnrollLoadScript
    @story US-API01-015
    @subtask ST-API01-015-IN-02
    @contract C-API01-01
    In plain words: `run(requests)` warms the app with a few calls, then sends `requests` enrolments of different people one after the other and times each
    call from the caller's side; the stage times come from the call log rows. No target time is stated for enrolment (open question), so nothing here passes or fails on speed.
    @dependencies enroll_app_kit
    Class RTM: US-API01-015 | ST-API01-015-IN-02 | C-API01-01
    """

    def run(self, requests: int = 1000) -> LoadReport:
        """
        @method EnrollLoadScript.run
        @story US-API01-015
        """
        if requests < 1:
            raise ValueError("requests must be at least 1")
        kit = build(per_minute=10**9)
        for i in range(WARM_UP):
            kit.enrol(payload=body(f"WARM-{i}", f"warm-face-{i}"))
        kit.log.rows.clear()
        times, ok = [], 0
        for i in range(requests):
            payload = body(f"E-{i}", f"face-{i}")
            started = time.perf_counter()
            response = kit.enrol(payload=payload)
            times.append((time.perf_counter() - started) * 1000)
            ok += response.status_code == 200
        ordered = sorted(times)
        stages: dict[str, list[float]] = {}
        for row in kit.log.rows:
            for name, value in row.timings_ms.items():
                stages.setdefault(name, []).append(float(value))
        return LoadReport(requests, ok, statistics.fmean(times), percentile(ordered, 0.50), percentile(ordered, 0.95), percentile(ordered, 0.99),
                          {name: statistics.fmean(values) for name, values in stages.items()})


class TestEnrollLoadTest:
    """
    @class TestEnrollLoadTest
    @story US-API01-015
    @subtask ST-API01-015-IN-02
    In plain words: a short run proves the script and its report; the 1,000-request run is made on demand and saved with the sprint results.
    """

    def test_tc_api01_015_p04(self):
        """
        @tc TC-API01-015-P04
        @story US-API01-015
        """
        report = EnrollLoadScript().run(60)
        assert report.sent == report.succeeded == 60
        assert 0 < report.p50_ms <= report.p95_ms <= report.p99_ms and report.mean_ms > 0

    def test_tc_api01_015_e04(self):
        """
        @tc TC-API01-015-E04
        @story US-API01-015
        """
        report = EnrollLoadScript().run(100)
        assert {"capture", "total"} <= set(report.stage_mean_ms) and report.stage_mean_ms["total"] > 0
        assert "p99" in report.text() and "stage means" in report.text()

    def test_the_percentile_is_the_nearest_rank(self):
        """
        @tc -
        @story US-API01-015
        """
        values = [float(i) for i in range(1, 101)]
        assert (percentile(values, 0.50), percentile(values, 0.95), percentile(values, 0.99), percentile(values, 1.0)) == (50.0, 95.0, 99.0, 100.0)
        assert percentile([7.0], 0.99) == 7.0

    def test_a_run_of_nothing_or_a_list_of_nothing_is_refused(self):
        """
        @tc -
        @story US-API01-015
        """
        import pytest

        with pytest.raises(ValueError):
            EnrollLoadScript().run(0)
        with pytest.raises(ValueError):
            percentile([], 0.5)


if __name__ == "__main__":
    print(EnrollLoadScript().run(int(sys.argv[1]) if len(sys.argv) > 1 else 1000).text())
