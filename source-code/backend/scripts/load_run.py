"""
@file     scripts/load_run.py
@module   Acceptance
@description
  A load and spike run against a running API, with the acceptance targets checked at the end.
  In plain words: sends requests from a number of workers in three phases (steady, spike, recovery), counts what came back and how fast, and says for each phase whether the targets were met (average and 95th percentile under 250 ms, at least 15 requests a second, server errors under 0.1 per cent). The key is read from the environment and never printed. It writes a JSON file and a short report.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@pseudo-source none (R123)
@lld-synced v0.1
@status   built
@story    US-API09-005, US-API09-006
@subtask  ST-API09-005-BE-01
@owasp    A04 A09
"""
import argparse
import json
import math
import os
import statistics
import sys
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from urllib.parse import urlparse

TARGETS = {"avg_ms": 250.0, "p95_ms": 250.0, "min_per_second": 15.0, "max_server_error_pct": 0.1}
KEY_ENV = "FDAPI_LOAD_KEY"
MOST_SECONDS = 600


@dataclass
class Sample:
    seconds: float
    status: int


@dataclass
class Phase:
    name: str
    workers: int
    seconds: float
    samples: list[Sample] = field(default_factory=list)


def percentile(values: list[float], pct: float) -> float:
    """Nearest-rank percentile of a list (0 for an empty one)."""
    if not values:
        return 0.0
    ordered = sorted(values)
    rank = max(1, math.ceil(pct / 100.0 * len(ordered)))
    return ordered[min(rank, len(ordered)) - 1]


def summarise(phase: Phase, targets: dict[str, float] | None = None) -> dict:
    """Counts, times and the verdict of one phase. A phase with no answer at all fails."""
    t = targets or TARGETS
    times = [s.seconds * 1000.0 for s in phase.samples]
    total = len(phase.samples)
    server_errors = sum(1 for s in phase.samples if s.status >= 500 or s.status == 0)
    refused = sum(1 for s in phase.samples if s.status == 429)
    per_second = total / phase.seconds if phase.seconds > 0 else 0.0
    errors_pct = 100.0 * server_errors / total if total else 100.0
    out = {"phase": phase.name, "workers": phase.workers, "seconds": round(phase.seconds, 1), "requests": total, "per_second": round(per_second, 1),
           "avg_ms": round(statistics.fmean(times), 1) if times else 0.0, "p50_ms": round(percentile(times, 50), 1), "p95_ms": round(percentile(times, 95), 1),
           "max_ms": round(max(times), 1) if times else 0.0, "server_errors": server_errors, "server_error_pct": round(errors_pct, 3), "rate_limited": refused}
    checks = {"avg_ms": out["avg_ms"] <= t["avg_ms"] and total > 0, "p95_ms": out["p95_ms"] <= t["p95_ms"] and total > 0,
              "throughput": per_second >= t["min_per_second"], "server_errors": errors_pct <= t["max_server_error_pct"] and total > 0}
    out["checks"], out["passed"] = checks, all(checks.values())
    return out


def render(result: dict) -> str:
    """The short report: one line per phase and the overall verdict."""
    lines = [f"Load run of {result['target']} ({result['method']} {result['path']})", "",
             "| Phase | Workers | Requests | Per second | Average ms | p95 ms | Max ms | Server errors | Rate limited | Result |", "|---|---|---|---|---|---|---|---|---|---|"]
    for p in result["phases"]:
        lines.append(f"| {p['phase']} | {p['workers']} | {p['requests']} | {p['per_second']} | {p['avg_ms']} | {p['p95_ms']} | {p['max_ms']} | {p['server_errors']} ({p['server_error_pct']}%) | {p['rate_limited']} | {'PASS' if p['passed'] else 'FAIL'} |")
    lines += ["", f"Targets: average and p95 up to {result['targets']['avg_ms']:g} ms, at least {result['targets']['min_per_second']:g} requests a second, server errors up to {result['targets']['max_server_error_pct']:g}%.",
              f"Overall: {'PASS' if result['passed'] else 'FAIL'}"]
    return "\n".join(lines)


def _once(url: str, method: str, body: bytes | None, headers: dict[str, str], timeout: float) -> Sample:
    request = urllib.request.Request(url, data=body, method=method, headers=headers)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as reply:  # noqa: S310 - the address is the one the operator typed, checked to be http(s)
            reply.read()
            return Sample(time.perf_counter() - started, reply.status)
    except urllib.error.HTTPError as err:
        err.read()
        return Sample(time.perf_counter() - started, err.code)
    except Exception:  # noqa: BLE001 - a timeout or refused connection counts as a failed request
        return Sample(time.perf_counter() - started, 0)


def run_phase(phase: Phase, url: str, method: str, body: bytes | None, headers: dict[str, str], timeout: float, pause: float = 0.0) -> Phase:
    """`workers` threads send one request after another until `seconds` have passed."""
    ends, lock = time.monotonic() + phase.seconds, threading.Lock()

    def worker() -> None:
        while time.monotonic() < ends:
            sample = _once(url, method, body, headers, timeout)
            with lock:
                phase.samples.append(sample)
            if pause:
                time.sleep(pause)

    threads = [threading.Thread(target=worker, daemon=True) for _ in range(phase.workers)]
    started = time.monotonic()
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=phase.seconds + timeout + 5)
    phase.seconds = time.monotonic() - started
    return phase


def run(base: str, path: str, method: str, body: bytes | None, key: str | None, workers: int, seconds: float, spike: int, timeout: float = 10.0,
        targets: dict[str, float] | None = None) -> dict:
    """Steady load, then `spike` times the workers for a third of the time, then the steady load again to see that it recovers."""
    headers = {"Accept": "application/json", **({"Content-Type": "application/json"} if body is not None else {}), **({"X-API-Key": key} if key else {})}
    url = base.rstrip("/") + path
    plan = [Phase("steady", workers, seconds), Phase("spike", workers * spike, max(5.0, seconds / 3)), Phase("recovery", workers, max(5.0, seconds / 3))]
    summaries = [summarise(run_phase(p, url, method, body, headers, timeout), targets) for p in plan]
    return {"target": urlparse(base).netloc or base, "method": method, "path": path, "targets": targets or TARGETS, "phases": summaries, "passed": all(s["passed"] for s in summaries)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Load and spike run with acceptance targets.")
    ap.add_argument("--base-url", required=True, help="https://host of the API to test")
    ap.add_argument("--path", default="/health/ready")
    ap.add_argument("--method", default="GET", choices=["GET", "POST"])
    ap.add_argument("--body-file", help="a JSON file to send as the body of a POST")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seconds", type=float, default=30.0)
    ap.add_argument("--spike", type=int, default=3, help="the spike uses this many times the workers")
    ap.add_argument("--out", help="write the JSON result here")
    args = ap.parse_args(argv)
    if urlparse(args.base_url).scheme not in ("http", "https") or not 1 <= args.workers <= 200 or not 1 <= args.spike <= 10 or not 1 <= args.seconds <= MOST_SECONDS:
        print("Use an http(s) address, 1 to 200 workers, a spike factor of 1 to 10 and 1 to 600 seconds.", file=sys.stderr)
        return 2
    body = open(args.body_file, "rb").read() if args.body_file else None  # noqa: SIM115
    result = run(args.base_url, args.path, args.method, body, os.environ.get(KEY_ENV), args.workers, args.seconds, args.spike)
    print(render(result))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
