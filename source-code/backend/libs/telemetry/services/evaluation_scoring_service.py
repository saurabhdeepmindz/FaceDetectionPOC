"""
@file     libs/telemetry/services/evaluation_scoring_service.py
@module   Accuracy and speed dashboard
@description
  EvaluationScoringService: turns labelled scores into FAR, FRR, APCER, BPCER, the two curves and the result digest.
  In plain words: a score at or above the threshold is accepted; FAR is the share of impostor trials accepted, FRR the share of genuine trials rejected,
  APCER the share of spoof attempts accepted as live, BPCER the share of real people rejected as spoofs. Only numbers go in and come out.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-07
@contract C-TEN10-02
@owasp   A04 A08 A09 AC-SEC-TEN-17-11 AC-SEC-TEN-17-12 AC-SEC-TEN-17-13
"""
import hashlib
import json
from dataclasses import dataclass

KINDS = ("genuine", "impostor", "attack", "bona_fide")
STEPS = [round(0.05 * n, 2) for n in range(1, 20)]  # curve points: thresholds 0.05 to 0.95


@dataclass(frozen=True)
class Trial:
    """One labelled score: the kind (genuine, impostor, attack, bona_fide) and the score in [0, 1]."""

    kind: str
    score: float


@dataclass(frozen=True)
class Scored:
    counts: dict[str, int]
    results: dict[str, float]
    points: list[tuple[str, float, float, float]]


def _pct(n: int, total: int) -> float:
    return round(100.0 * n / total, 4) if total else 0.0


class EvaluationScoringService:
    """
    @class EvaluationScoringService
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-07
    In plain words: pure arithmetic over scores; it refuses a trial of an unknown kind or a score outside 0 to 1, and a set with no trial on one side of a pair.
    @dependencies none
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-07 | C-TEN10-02 | A04
    """

    def score(self, trials: list[Trial], threshold: float, liveness_threshold: float) -> Scored:
        for t in trials:
            if t.kind not in KINDS:
                raise ValueError(f"Unknown trial kind: {t.kind}")
            if not 0.0 <= t.score <= 1.0:
                raise ValueError("A score must be between 0 and 1.")
        for t in (threshold, liveness_threshold):
            if not 0.0 < t < 1.0:
                raise ValueError("A threshold must be between 0 and 1.")
        by = {k: [t.score for t in trials if t.kind == k] for k in KINDS}
        counts = {k: len(v) for k, v in by.items()}
        if not (by["genuine"] and by["impostor"]) and not (by["attack"] and by["bona_fide"]):
            raise ValueError("The set needs genuine and impostor trials, or attack and bona fide trials, or both.")
        results: dict[str, float] = {}
        points: list[tuple[str, float, float, float]] = []
        if by["genuine"] and by["impostor"]:
            results["far"] = self._far(by["impostor"], threshold)
            results["frr"] = self._frr(by["genuine"], threshold)
            points += [("threshold", x, self._far(by["impostor"], x), self._frr(by["genuine"], x)) for x in STEPS]
        if by["attack"] and by["bona_fide"]:
            results["apcer"] = self._far(by["attack"], liveness_threshold)
            results["bpcer"] = self._frr(by["bona_fide"], liveness_threshold)
            points += [("spoof", x, self._far(by["attack"], x), self._frr(by["bona_fide"], x)) for x in STEPS]
        return Scored(counts, results, points)

    @staticmethod
    def _far(scores: list[float], x: float) -> float:
        return _pct(sum(1 for s in scores if s >= x), len(scores))

    @staticmethod
    def _frr(scores: list[float], x: float) -> float:
        return _pct(sum(1 for s in scores if s < x), len(scores))

    @staticmethod
    def digest(label: str, model_version: str, counts: dict[str, int], results: dict[str, float], points: list[tuple[str, float, float, float]]) -> str:
        """A SHA-256 of everything stored for the run; a change made behind the application no longer matches it."""
        body = json.dumps({"label": label, "model": model_version, "counts": counts, "results": results, "points": points}, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(body.encode("utf-8")).hexdigest()
