"""
@file     scripts/smoke_real_models.py
@module   Device API: recognition
@description
  A by-hand check of the real model parts with one face picture: detection, the gate figures, the template, the same face again, and the live-person score.
  In plain words: `python scripts/smoke_real_models.py ../models face.jpg` prints what the real models make of one picture (it is not part of the automatic gate).
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-04
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from apps.recognition_api.runtime.pipeline_wiring import real_parts  # noqa: E402
from config.models import ModelSettings  # noqa: E402
from libs.liveness import ChallengeService  # noqa: E402
from libs.pipeline.policies.gate_profile_policy import GateProfilePolicy  # noqa: E402


def main(models_dir: str, picture: str) -> int:
    """Runs the real parts on one picture and prints the figures; returns 0 when a face was found and read."""
    decoder, embedder, live, gate, *_ = real_parts(ModelSettings(model_dir=models_dir), ChallengeService(store=None))  # type: ignore[arg-type]
    image = decoder.decode(Path(picture).read_bytes())
    verdict = gate.assess([image], GateProfilePolicy().enrol_profile())
    print("gate:", "pass" if verdict.passed else verdict.code, verdict.figures)
    if not verdict.passed:
        return 1
    started = time.perf_counter()
    template = embedder.embed(image)
    print(f"template: {len(template.vector)} numbers, version {template.model_version}, {(time.perf_counter() - started) * 1000:.0f} ms (the first call loads the model)")
    seen = live.check([image], "single")
    print("live person:", seen.is_live, seen.score, seen.code)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python scripts/smoke_real_models.py <models folder> <face picture>")
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1], sys.argv[2]))
