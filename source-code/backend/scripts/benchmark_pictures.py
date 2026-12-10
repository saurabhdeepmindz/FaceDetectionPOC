"""
@file     scripts/benchmark_pictures.py
@module   Accuracy and speed dashboard
@description
  The trial runner of the evaluation command: reads a folder of test pictures, runs the real models on them and writes the file of labelled scores that `scripts/evaluate.py` stores.
  In plain words: `python -m scripts.benchmark_pictures --pictures <folder> --out scores.csv` compares every pair of pictures of one person (genuine) and of different people (impostor), and
  scores each picture of a real person and each attack picture (a photo or screen shown to the camera) with the live-person model. Folder layout: `genuine/<person>/*.jpg` (two or more
  pictures per person) and `attacks/*.jpg` (optional). Only `kind,score` is written: no picture name, person name, picture or template leaves the run. A picture that fails the gate is counted, not scored.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.2.md
@pseudo-source none (R110)
@lld-synced v0.2
@status   built
@story    US-TEN10-015
@subtask  ST-TEN10-015-IN-01
@contract C-TEN10-02
@owasp   A02 A09
"""
import argparse
import csv
import itertools
import math
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

BACKEND = str(Path(__file__).resolve().parents[1])  # runs as a plain script
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

PICTURES = ("*.jpg", "*.jpeg", "*.png")
MAX_PICTURES = 5000


@dataclass(frozen=True)
class Report:
    """What a run found: the labelled scores, how many pictures were scored and how many the gate refused (counts only)."""

    rows: list[tuple[str, float]]
    scored: int
    refused: int
    people: int


def _files(folder: Path) -> list[Path]:
    found = sorted({p for pattern in PICTURES for p in folder.glob(pattern)})
    if len(found) > MAX_PICTURES:
        raise ValueError("Too many pictures in one folder.")
    return found


def _cosine(a: Sequence[float], b: Sequence[float]) -> float:
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return 0.0 if norm == 0 else max(0.0, min(1.0, sum(x * y for x, y in zip(a, b, strict=True)) / norm))


def score_folder(parts: Any, folder: Path, gate_profile: Any = None) -> Report:
    """
    Runs the parts (`decoder`, `embedder`, `live`, `gate` as made by the device API wiring) over the folder and returns the labelled scores.
    A person with one usable picture gives no genuine pair but still takes part in the impostor pairs.
    """
    decoder, embedder, live, gate = parts
    rows: list[tuple[str, float]] = []
    scored = refused = 0

    def read(path: Path) -> Any | None:
        nonlocal scored, refused
        try:
            image = decoder.decode(path.read_bytes())
            if not gate.assess([image], gate_profile).passed:
                refused += 1
                return None
        except Exception:  # noqa: BLE001 - an unreadable picture is counted, never fatal and never named
            refused += 1
            return None
        scored += 1
        return image

    people: dict[str, list[tuple[Any, tuple[float, ...]]]] = {}
    genuine_dir = folder / "genuine"
    for person in sorted(p for p in genuine_dir.iterdir() if p.is_dir()) if genuine_dir.is_dir() else []:
        kept = []
        for path in _files(person):
            image = read(path)
            if image is not None:
                kept.append((image, tuple(embedder.embed(image).vector)))
                rows.append(("bona_fide", max(0.0, min(1.0, float(live.check([image], "single").score)))))
        if kept:
            people[person.name] = kept
    for kept in people.values():
        rows += [("genuine", _cosine(a[1], b[1])) for a, b in itertools.combinations(kept, 2)]
    for first, second in itertools.combinations(people.values(), 2):
        rows += [("impostor", _cosine(a[1], b[1])) for a in first for b in second]
    attacks = folder / "attacks"
    for path in _files(attacks) if attacks.is_dir() else []:
        image = read(path)
        if image is not None:
            rows.append(("attack", max(0.0, min(1.0, float(live.check([image], "single").score)))))
    return Report(rows, scored, refused, len(people))


def write_scores(rows: list[tuple[str, float]], out: Path) -> None:
    """The two-column file `scripts/evaluate.py` reads."""
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["kind", "score"])
        writer.writerows((kind, f"{score:.4f}") for kind, score in rows)


def summary(report: Report) -> str:
    """Counts only, and the two figures that show at once whether the set separates people (average genuine and impostor score)."""
    counts = {kind: sum(1 for k, _ in report.rows if k == kind) for kind in ("genuine", "impostor", "bona_fide", "attack")}

    def mean(kind: str) -> str:
        values = [s for k, s in report.rows if k == kind]
        return f"{sum(values) / len(values):.3f}" if values else "-"

    return (f"{report.scored} pictures scored, {report.refused} refused by the gate, {report.people} people. Trials: {counts}. "
            f"Average genuine {mean('genuine')}, impostor {mean('impostor')}, real-person live score {mean('bona_fide')}, attack live score {mean('attack')}.")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Score a folder of test pictures with the real models and write the labelled scores.")
    parser.add_argument("--pictures", required=True, help="folder with genuine/<person>/*.jpg and optional attacks/*.jpg")
    parser.add_argument("--out", required=True, help="the scores file to write (kind,score)")
    parser.add_argument("--models", default="../models", help="the folder of the model files")
    args = parser.parse_args(argv[1:])
    folder = Path(args.pictures)
    if not folder.is_dir():
        sys.stderr.write("The pictures folder was not found.\n")
        return 2
    from apps.recognition_api.runtime.pipeline_wiring import real_parts
    from config.models import ModelSettings
    from libs.liveness import ChallengeService
    from libs.pipeline.policies.gate_profile_policy import GateProfilePolicy

    decoder, embedder, live, gate, *_ = real_parts(ModelSettings(model_dir=args.models), ChallengeService(store=None))  # type: ignore[arg-type]
    try:
        report = score_folder((decoder, embedder, live, gate), folder, GateProfilePolicy().enrol_profile())
    except ValueError as problem:
        sys.stderr.write(f"Not scored: {problem}\n")
        return 1
    write_scores(report.rows, Path(args.out))
    sys.stdout.write(summary(report) + "\n")
    return 0 if report.rows else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main(sys.argv))
